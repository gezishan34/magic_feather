

export class ObjectUtils {
    static assignUpdate(target: any, source: any) {
        // 步骤1：获取 obj1 的所有自身属性名
        const targetKeys = Object.keys(target);

        // 步骤2：筛选 obj2 中仅存在于 obj1 中的属性，生成筛选后的对象
        const filteredObj: Record<string, any> = {};
        for (const key of Object.keys(source)) {
            if (targetKeys.includes(key)) { // 仅保留 obj1 已有的属性
                filteredObj[key] = source[key];
            }
        }

        // 步骤3：用筛选后的对象更新 obj1（不新增属性）
        Object.assign(target, filteredObj);
    }
}