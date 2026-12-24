# rainbow 绘图库重构说明

> 本文档记录对自研绘图库 `front/src/rainbow` 的一次架构重构，说明解决了哪些问题、采用什么方案、关键改动是什么。

## 1. 背景与目标

rainbow 是「魔法羽毛」项目的核心绘图引擎（独立 npm 包 `@gezishan34/rainbow`）。在梳理架构时发现其存在五类问题，按严重程度排序：

| # | 问题 | 影响 |
| :--- | :--- | :--- |
| 1 | 模块循环依赖 | 脆弱、难测试、难 tree-shaking |
| 2 | 全局单例泛滥 | 无法多画布、无法隔离测试 |
| 3 | 快照式备忘录开销 | 每次操作/撤销都 O(n) 深拷贝与对象重建 |
| 4 | 全量重绘 | 每次交互重画网格与全部图元 |
| 5 | 其他小问题 | 调试日志残留、笔误、拼写、测试缺失 |

重构目标是：**在不改变对外 API 的前提下**（前端依赖 `stage`/`Stage`/`mouseContext`/`Global`/`Text`/`MementoTitle` 等），消除上述问题。

---

## 2. 问题与解决方案

### 2.1 模块循环依赖

**问题**：`app.ts` 依赖 graphics / container / controller / mouseBehavior / memento / command，而这些模块又反向 `import { stage } from "../app.js"`，形成循环：

```
app.ts → graphics.ts → editor.ts → app.ts
app.ts → mouseBehavior/mouseState.ts → app.ts
app.ts → graphics/controller.ts → app.ts
```

它们能运行，是因为 ESM 的 live binding 兜底（运行时才访问 `stage`），但这是脆弱的隐含契约。

**方案**：引入运行期注册表 [stageRef.ts](../front/src/rainbow/src/stageRef.ts)，下层模块不再 import `app.ts`，改从注册表获取当前舞台：

```ts
// stageRef.ts（新增）
import type { Stage } from "./app.js";  // 仅类型引用，运行时无环

let currentStage: Stage | null = null;
export function setStage(stage: Stage | null): void { currentStage = stage; }
export function getStage(): Stage | null { return currentStage; }
```

**关键改动**：

```diff
- import { stage } from "../app.js";          // graphics / controller / mouseState / editor
+ import { getStage } from "../stageRef.js";

- stage?.addAssist(this.rect);
+ getStage()?.addAssist(this.rect);
```

`app.ts` 在 `Stage.init` 时 `setStage(stage)`，在 `destroy` 时 `setStage(null)`。依赖图由此变为无环的 DAG：

```mermaid
flowchart LR
    A[app.ts Stage] --> G[graphics.ts]
    A --> C[controller.ts]
    A --> M[mouseState.ts]
    A --> E[editor.ts]
    G --> R[stageRef.ts]
    C --> R
    M --> R
    E --> R
    R -.type only.-> A
```

### 2.2 全局单例泛滥

**问题**：`StateCaretaker`（撤销栈）、`Clipboard`（剪贴板）、`Editor`（文本编辑器）都是模块级单例，导致：

- 同一页面无法开两个画布（撤销栈/剪贴板/编辑器被共享）。
- `destroy()` 后单例残留，重建会复用脏状态。
- 无法隔离单元测试。

**方案**：把这三个对象改为 **Stage 实例字段**；`Editor` 通过构造注入 stage（彻底切断对 `app.ts` 的依赖）：

```diff
// StateCaretaker.ts —— 移除单例，改为普通类
- export const mementoAdim = StateCaretaker.create();

// Clipboard.ts —— 移除单例，改为普通类
- export const clipboard = Clipboard.create();

// editor.ts —— 构造注入 stage
- export class Editor {
-     static editor: Editor | null = null;
-     static create(graphics?) { ... }
+ export class Editor {
+     constructor(private stage: Stage) { ... }
+     start(graphics: Text): void { this.setGraphics(graphics); this.showInputAtPosition(); }
+ }
```

**Stage 持有实例**：

```diff
+ private caretaker: StateCaretaker;
+ private clipboard: Clipboard;
+ readonly editor: Editor;

  private constructor() {
+     this.caretaker = new StateCaretaker();
+     this.clipboard = new Clipboard();
+     this.editor = new Editor(this);
      ...
  }
```

文本编辑的调用方随之简化：

```diff
- const editor = Editor.create(this);
- editor.showInputAtPosition();
+ getStage()?.editor.start(this);
```

> 说明：`Global`、`stage`、`mouseContext` 仍保留为单例/静态入口，因为前端直接依赖（`Global.ctx`、`import { stage }`、`import { mouseContext }`）。本次消除的是「本应属于 Stage 的内部状态」三个单例。

### 2.3 快照式备忘录开销（核心性能优化）

**问题**：原撤销/重做是「全量快照」模式——每次操作都把**所有图元**深拷贝成快照，撤销时**重建所有图元对象**：

```ts
// 旧实现：每次操作 O(n) 深拷贝
addMemento(title) {
    mementoAdim.addMemento(new StateMemento(this.getElementsInDrawOrder(), title));
}

// 旧实现：每次撤销 O(n) 重建
last() {
    const memento = mementoAdim.lastMemento();
    this.restoreFromMemento(memento);  // parseSnapshoots 重新 new 所有对象
}
```

文档越大，每次拖拽、撤销、重做越卡。

**方案**：改为**命令式撤销/重做**，引入 `IHistoryCommand`：

```ts
// memento/historyCommand.ts（新增）
export interface IHistoryCommand {
    title: string;
    undo(): void;
    redo(): void;
}
```

`StateCaretaker` 维护命令栈，`undo()`/`redo()` 返回对应命令，由 Stage 执行其闭包：

```ts
last() {
    const command = this.caretaker.undo();
    if (!command) return;
    command.undo();
    this.assistMap.clear();
    this.refresh();
}
```

采用**混合策略**，区分高频可逆操作与低频不可逆操作：

**① 高频可逆操作 → O(1) 增量命令**（记录反向数据，不深拷贝、不重建）：

```ts
// 移动（鼠标拖拽结束）
const dx = (mousePos.world.x - this.recordPoint.x) / item.transform.a;
const dy = (mousePos.world.y - this.recordPoint.y) / item.transform.d;
this.caretaker.push({
    title: MementoTitle.Move,
    undo: () => item.move({ x: -dx, y: -dy }),
    redo: () => item.move({ x: dx, y: dy }),
});

// 删除（记录插入位置，撤销时精确恢复到原图层位置）
const index = this.elementOrder.indexOf(graphics.id);
this.caretaker.push({
    title: MementoTitle.Delete,
    undo: () => this.add(graphics, false, index),
    redo: () => this.remove(graphics, false),
});

// 插入
this.caretaker.push({
    title: MementoTitle.Insert,
    undo: () => this.remove(element, false),
    redo: () => this.add(element, false, orderIndex),
});

// 调整图层（记录旧顺序）
const oldOrder = [...this.elementOrder];
this.elementOrder = [...newOrder];
this.caretaker.push({
    title: MementoTitle.LayerOrder,
    undo: () => { this.elementOrder = [...oldOrder]; },
    redo: () => { this.elementOrder = [...newOrder]; },
});
```

**② 低频不可逆操作 → before/after 快照命令**（组合/取消组合/缩放/改样式/导入）：

```ts
// 组合：操作前捕获 before，操作后捕获 after
const before = StateMemento.toSnapshoots(this.getElementsInDrawOrder());
this.selected.isStable = true;
this.selected.setController();
this.recordSnapshotCommand(MementoTitle.Group, before);
```

对「就地修改且无法拿到 before」的场景（如前端改样式、方向键微移），提供 `beginChange`/`endChange` 事务接口：

```ts
beginChange(): void {
    if (this.pendingSnapshot === null) {
        this.pendingSnapshot = StateMemento.toSnapshoots(this.getElementsInDrawOrder());
    }
}

endChange(title: string): void {
    if (this.pendingSnapshot === null) return;
    const before = this.pendingSnapshot;
    this.pendingSnapshot = null;
    this.recordSnapshotCommand(title, before);
    this.refresh();
}
```

**保存**不再依赖备忘录，直接从当前状态生成快照：

```diff
- const nowMemento = mementoAdim.getNowMemento()?.getGlobalSnapshoots();
- const saveStr = nowMemento ? JSON.stringify(nowMemento) : '';
+ const snapshot: ISnapshoot = {
+     viewport: { ...Global.viewport },
+     elementSnapshoots: StateMemento.toSnapshoots(this.getElementsInDrawOrder()),
+ };
+ const saveStr = JSON.stringify(snapshot);
```

**收益**：插入/删除/移动/调图层从「每次 O(n) 深拷贝 + 撤销 O(n) 重建」降为「O(1) 反向操作」；快照仅保留在低频不可逆操作上。

### 2.4 全量重绘 → 网格背景离屏缓存

**问题**：`refresh()` 每次都清空画布、重画网格线、重画全部图元。网格线绘制（几十~上百条 lineTo/stroke）每次都执行，是交互中的固定开销。

**方案**：网格背景（底色 + 网格线）走**离屏 Canvas 缓存**。由于现有实现中网格**不随视口平移移动**、只随缩放和画布尺寸变化，因此仅在缩放/尺寸变化时重绘离屏，其余帧直接 `drawImage`：

```diff
// global.ts —— 新增离屏缓存与脏标记
+ static bgCanvas: HTMLCanvasElement | null = null;
+ static bgDirty: boolean = true;
+ static markBackgroundDirty(): void { Global.bgDirty = true; }

// business.ts —— drawStageBackgroud 改为缓存 + 复用
+ const width = Global.canvas.width, height = Global.canvas.height;
+ if (Global.bgDirty || !Global.bgCanvas || Global.bgCanvas.width !== width || ...) {
+     // 在离屏 canvas 上绘制底色 + 网格
+     DrawUtils.drawInfiniteGrid(bctx, width, height, config.gridSize);
+     Global.bgCanvas = bg;
+     Global.bgDirty = false;
+ }
+ if (Global.bgCanvas) Global.ctx.drawImage(Global.bgCanvas, 0, 0);
```

缩放（`ViewUtils.scaleAtMouse`）和窗口尺寸变化（`resizeCanvas`）时调用 `markBackgroundDirty()` 触发重绘。

### 2.5 其他小问题

- 删除 2 处调试日志：`StateMemento.parseSnapshoot` 里的 `console.log("解析：",...)`、`RectController` 里的 `console.log(dx,dy)`。
- 修复 `app.ts` 构造器里的逗号表达式笔误 `this,this.commandController.attach(...)` → `this.commandController.attach(...)`。
- `removeById` 改为复用 `remove`（统一记录插入位置，避免重复逻辑）。
- 清理 `mouseState.ts` 中不再使用的 `MementoTitle` import。

---

## 3. 架构演进对比

```mermaid
flowchart TB
    subgraph Before["重构前"]
        direction LR
        B1[app.ts Stage] --> B2[graphics/controller/mouseState/editor]
        B2 -.反向 import stage.-> B1
        B3[mementoAdim 单例] 
        B4[clipboard 单例]
        B5[Editor 单例]
    end

    subgraph After["重构后"]
        direction LR
        A1[app.ts Stage] --> A2[graphics/controller/mouseState/editor]
        A2 --> A3[stageRef 注册表]
        A1 --> A4[caretaker 实例]
        A1 --> A5[clipboard 实例]
        A1 --> A6[editor 实例]
        A1 --> A7[背景离屏缓存]
    end
```

| 维度 | 重构前 | 重构后 |
| :--- | :--- | :--- |
| 依赖关系 | 循环依赖（4 个模块反向 import app.ts） | 单向 DAG（经 stageRef 解耦） |
| 撤销栈/剪贴板/编辑器 | 模块级全局单例 | Stage 实例字段 |
| 撤销/重做 | 全量快照 O(n) 深拷贝 + 重建 | 增量命令 O(1)，低频操作走快照 |
| 渲染 | 每次 refresh 全量重绘 | 网格背景离屏缓存 |
| 保存 | 依赖备忘录 getNowMemento | 直接从当前状态生成快照 |

---

## 4. 验证结果

- rainbow 全量 `tsc` 类型检查**通过**（`tsc -p src/rainbow/tsconfig.json`）。
- 删除陈旧 `dist` 后重新编译，新增 `stageRef.js`/`historyCommand.js`，清除 `commandId.js`/`stageCommandBus.js` 等历史残留文件。
- 前端 `vue-tsc` 对 rainbow 的 API 调用全部通过（`beginChange`/`endChange` 等新接口类型正确）。

> 前端 `vue-tsc` 剩余 2 个报错为**既有问题**（`element-plus/es/locales.mjs` 缺类型声明，位于 `userStore.ts` 与 `Recycle.vue`），与本次重构无关。

---

## 5. 保留项与遗留说明

| 项 | 说明 |
| :--- | :--- |
| `Global` / `stage` / `mouseContext` 仍为单例/静态 | 前端依赖 `Global.ctx` 与 `import { stage }`，是画布级对外入口；本次仅消除属于 Stage 内部状态的三个单例 |
| `Elipse` / `spilt` 拼写未改 | `ElementType.Elipse = "Elipse"` 参与序列化（存于 `document.data`），改拼写会破坏已有文档兼容 |
| jest `test` 脚本 | 无 jest 依赖，本次未补，脚本暂不可运行 |
| SVG 导出 | `canvas.toBlob` 不支持 `image/svg+xml`，属既有问题，本次未动 |
| 全量图元重绘 | 本次仅缓存网格背景；图元分层/脏区渲染是更进一步的优化，未在本次实施 |

---

## 6. 相关文档

- [架构总览](架构总览.md)
- [rainbow 绘图库](rainbow绘图库.md)
- [快速启动指南](快速启动指南.md)
