# 魔法羽毛 (Magic Feather) 项目文档

## 项目概述

魔法羽毛是一个在线绘图协作平台，类似于在线版的绘图工具，支持用户创建、编辑、保存和管理绘图文档。项目采用前后端分离架构。

## 技术栈

### 前端 (front/)
- **框架**: Vue 3.5.24 + TypeScript 5.9.3
- **构建工具**: Vite (rolldown-vite@7.2.5)
- **路由**: Vue Router 4.6.4
- **状态管理**: Pinia 3.0.4
- **UI组件库**: Element Plus 2.11.9
- **HTTP客户端**: Axios 1.13.2
- **自动导入**: unplugin-auto-import + unplugin-vue-components
- **核心绘图引擎**: Rainbow (自研绘图库，位于 `front/src/rainbow/`)

### 后端 (back/)
- **框架**: Spring Boot 3.5.6
- **Java版本**: 17
- **数据库**: MySQL (通过 MyBatis Plus 3.5.10.1 访问)
- **缓存**: Redis (Spring Data Redis + Commons Pool2)
- **对象存储**: 阿里云 OSS 3.16.3
- **邮件服务**: Spring Boot Mail
- **加密**: Bouncy Castle 1.70 (支持国密算法)
- **工具库**: Hutool 5.8.40
- **构建工具**: Maven

## 项目结构

### 前端目录结构
```
front/
├── src/
│   ├── rainbow/              # 自研绘图引擎库
│   │   ├── src/
│   │   │   ├── app.ts        # 应用核心
│   │   │   ├── graphics/     # 图形对象
│   │   │   ├── mouseBehavior/# 鼠标行为
│   │   │   ├── memento/      # 备忘录模式(撤销/重做)
│   │   │   ├── decorator/    # 装饰器
│   │   │   ├── enum/         # 枚举定义
│   │   │   └── utils/        # 工具函数
│   ├── route_view/           # 路由页面组件
│   │   ├── Home.vue          # 主页
│   │   ├── Editor.vue        # 绘图编辑器
│   │   ├── Profile.vue       # 个人文档中心
│   │   ├── Personal.vue      # 个人信息
│   │   ├── UpdatePassword.vue# 修改密码
│   │   ├── Recycle.vue       # 回收站
│   │   └── entranceChild/    # 登录注册子页面
│   ├── components/           # 通用组件
│   │   ├── BottomBar.vue     # 底部工具栏
│   │   ├── ContextMenu.vue   # 右键菜单
│   │   └── ShortcutTable.vue # 快捷键表
│   ├── general/              # 通用对话框组件
│   │   ├── InputDialog.vue   # 输入对话框
│   │   ├── SelectDialog.vue  # 选择对话框
│   │   └── BatchActionsBar.vue # 批量操作栏
│   ├── stores/               # Pinia状态管理
│   │   └── userStore.ts      # 用户状态
│   ├── axios/                # HTTP请求封装
│   │   ├── request.ts        # 请求实例和API
│   │   └── types.ts          # 类型定义
│   ├── utils/                # 工具函数
│   │   ├── hintUtil.ts       # 提示工具
│   │   └── objectUtil.ts     # 对象工具
│   ├── check/                # 类型检查和常量
│   │   ├── types.ts          # TypeScript类型定义
│   │   └── constant.ts       # 常量定义
│   ├── router/               # 路由配置
│   │   └── index.ts
│   ├── App.vue               # 根组件
│   ├── main.ts               # 应用入口
│   └── style.css             # 全局样式
└── package.json
```

### 后端目录结构
```
back/
└── src/main/java/com/gezishan/magicfeather/
    ├── MagicFeatherApplication.java  # 启动类
    ├── config/                       # 配置类
    │   ├── CorsConfig.java           # 跨域配置
    │   ├── InterceptorConfig.java    # 拦截器配置
    │   └── MyBatisPlusConfig.java    # MyBatis Plus配置
    ├── constant/                     # 常量配置
    │   ├── CorsProperties.java       # 跨域属性
    │   ├── JwtProperties.java        # JWT属性
    │   ├── OSSProperties.java        # OSS属性
    │   ├── MailProperties.java       # 邮件属性
    │   └── RedisConstant.java        # Redis常量
    ├── context/                      # 上下文
    │   └── UserContext.java          # 用户上下文(ThreadLocal)
    ├── controller/                   # 控制器层
    │   ├── UserController.java       # 用户接口
    │   ├── DocumentController.java   # 文档接口
    │   ├── DirectoryController.java  # 目录接口
    │   ├── ResourceController.java   # 资源接口
    │   ├── FileController.java       # 文件上传接口
    │   └── MailController.java       # 邮件接口
    ├── service/                      # 服务层
    │   ├── impl/                     # 服务实现
    │   ├── UserService.java
    │   ├── DocumentService.java
    │   ├── DirectoryService.java
    │   ├── ResourceService.java
    │   ├── FileService.java
    │   └── MailService.java
    ├── mapper/                       # 数据访问层
    │   ├── UserMapper.java
    │   ├── DocumentMapper.java
    │   ├── DirectoryMapper.java
    │   └── ResourceMapper.java
    ├── pojo/                         # 数据对象
    │   ├── entity/                   # 实体类
    │   │   ├── User.java             # 用户实体
    │   │   ├── Document.java         # 文档实体
    │   │   ├── Directory.java        # 目录实体
    │   │   └── Resource.java         # 资源实体
    │   ├── dto/                      # 数据传输对象
    │   │   ├── UserDto.java
    │   │   ├── UserLoginDto.java
    │   │   ├── DocumentDto.java
    │   │   ├── DocumentQueryDto.java
    │   │   ├── DirectoryDto.java
    │   │   ├── BatchDocumentDto.java
    │   │   ├── BatchOperDto.java
    │   │   └── EmailCodeDto.java
    │   └── vo/                       # 视图对象
    │       ├── UserVo.java
    │       ├── DocumentVo.java
    │       └── DirectoryVo.java
    ├── interceptor/                  # 拦截器
    │   └── LoginInterceptor.java     # 登录拦截器(JWT验证)
    ├── exception/                    # 异常处理
    │   ├── BusinessException.java    # 业务异常
    │   ├── ExceptionCell.java        # 异常单元
    │   └── GlobalExceptionCapture.java # 全局异常捕获
    ├── result/                       # 统一响应
    │   └── Result.java               # 统一返回结果
    └── utils/                        # 工具类
        ├── JwtUtil.java              # JWT工具
        ├── AliOSSUtil.java           # 阿里云OSS工具
        └── UserUtil.java             # 用户工具
```

## 核心功能模块

### 1. 用户系统
- **注册/登录**: 支持邮箱验证码注册，JWT令牌认证
- **用户信息管理**: 昵称、头像、性别、个人介绍等
- **用户等级**: 普通用户(0)、VIP(1)、SVIP(2)
- **积分系统**: 用户积分管理
- **密码修改**: 支持修改密码功能

### 2. 文档管理
- **文档CRUD**: 创建、读取、更新、删除文档
- **文档属性**:
  - 文档名称、数据(JSON格式的绘图数据)
  - 文档大小(字节数)
  - 标签、收藏状态、协作状态
  - 所属目录、回收站状态
- **批量操作**: 支持批量修改、批量回收
- **回收站**: 软删除机制，可恢复
- **文档查询**: 支持分页查询、条件查询、按用户/目录查询

### 3. 目录管理
- **目录结构**: 用户可创建目录组织文档
- **目录操作**: 创建、重命名、删除目录
- **回收站**: 目录也支持回收站功能

### 4. 绘图编辑器 (Rainbow引擎)
- **Canvas绘图**: 基于HTML5 Canvas的自研绘图引擎
- **图形对象**: 支持多种图形类型
- **鼠标交互**: 完整的鼠标行为系统
- **撤销/重做**: 基于备忘录模式实现
- **保存机制**: 
  - 自动保存回调
  - 页面卸载前提示未保存内容
  - 支持新建文档和更新现有文档
- **导出功能**: 支持导出为图片等格式

### 5. 文件上传
- **阿里云OSS**: 文件上传到阿里云对象存储
- **头像上传**: 用户头像上传功能
- **文件大小限制**: 单文件10MB，单次请求100MB

### 6. 邮件服务
- **验证码发送**: 注册时发送邮箱验证码
- **验证码验证**: Redis存储验证码，5分钟有效期

## 数据模型

### User (用户表)
```java
- userId: Long (主键)
- account: String (账号)
- name: String (昵称)
- password: String (密码)
- gender: Short (性别: 0女/1男)
- userRank: Integer (级别: 0普通/1VIP/2SVIP)
- phone: String (手机号)
- email: String (邮箱)
- info: String (个人介绍)
- avatar: String (头像URL)
- point: Integer (积分)
- createDate: LocalDateTime (创建时间)
- updateDate: LocalDateTime (更新时间)
```

### Document (文档表)
```java
- documentId: Long (主键)
- userId: Long (用户ID)
- directoryId: Long (目录ID)
- data: String (文档数据-JSON)
- name: String (文档名称)
- size: Long (文档大小-字节)
- label: String (标签)
- isCooperation: Boolean (是否协作)
- isCollection: Boolean (是否收藏)
- isRecycle: Boolean (是否回收)
- createDate: LocalDateTime (创建时间)
- updateDate: LocalDateTime (更新时间)
```

### Directory (目录表)
```java
- directoryId: Long (主键)
- userId: Long (用户ID)
- name: String (目录名称)
- isRecycle: Boolean (是否回收)
- createDate: LocalDateTime (创建时间)
- updateDate: LocalDateTime (更新时间)
```

### Resource (资源表)
```java
- 用于存储其他资源信息
```

## 路由配置

### 前端路由
- `/` - 主页 (Home)
- `/editor` - 绘图编辑器 (Editor)
- `/profile` - 个人文档中心 (Profile)
- `/personal` - 个人信息 (Personal)
- `/updatePassword` - 修改密码 (UpdatePassword)
- `/recycle` - 回收站 (Recycle)
- `/entrance` - 登录注册入口 (Entrance)
  - `/entrance/login` - 登录页
  - `/entrance/register` - 注册页

### 后端API路由
- `/user/**` - 用户相关接口
- `/document/**` - 文档相关接口
- `/directory/**` - 目录相关接口
- `/resource/**` - 资源相关接口
- `/file/**` - 文件上传接口
- `/mail/**` - 邮件相关接口

## 配置说明

### 后端配置 (application.yml)
- **数据库**: MySQL连接配置
- **Redis**: 缓存配置
- **邮件**: SMTP邮件服务配置
- **JWT**: 令牌密钥和过期时间(默认1天)
- **OSS**: 阿里云对象存储配置
- **跨域**: CORS跨域配置
- **日志**: Logback日志配置(14天保留，单文件100MB)
- **MyBatis Plus**: 下划线转驼峰，自动ID生成

### 前端配置
- **开发服务器**: `npm run dev` (支持 --host)
- **构建**: `npm run build` (使用 vue-tsc + vite)
- **预览**: `npm run preview`

## 安全机制

### 认证授权
- **JWT令牌**: 基于JWT的无状态认证
- **登录拦截器**: 拦截需要登录的接口
- **用户上下文**: ThreadLocal存储当前用户信息

### 数据安全
- **密码加密**: 使用Bouncy Castle加密库
- **国密算法**: 支持国密SM2/SM3/SM4算法
- **HTTPS**: 生产环境建议使用HTTPS

### 业务安全
- **文档权限**: 用户只能操作自己的文档
- **文档名唯一**: 同一用户下文档名不能重复
- **软删除**: 回收站机制防止误删
- **邮箱验证**: 注册需要邮箱验证码

## 状态管理

### Pinia Store (userStore)
```typescript
- userInfo: IUser (用户信息)
- isLoggedIn: boolean (登录状态)
- updateLocalDate(token) (更新本地数据)
- clearData() (清除用户数据)
- loadUserFromStorage() (从localStorage加载用户信息)
```

### LocalStorage
- `token`: JWT令牌

## 开发规范

### 命名规范
- **Java**: 驼峰命名法 (camelCase)
- **数据库**: 下划线命名法 (snake_case)
- **前端**: 驼峰命名法 (camelCase)
- **组件**: 大驼峰命名法 (PascalCase)

### 数据转换
- **前后端**: Jackson自动转换 snake_case ↔ camelCase
- **MyBatis Plus**: 自动转换下划线到驼峰

### 异常处理
- **全局异常捕获**: GlobalExceptionCapture
- **业务异常**: BusinessException + ExceptionCell
- **统一响应**: Result<T> 包装返回数据

### 日志规范
- **全局日志级别**: INFO
- **业务包日志**: DEBUG
- **Spring框架**: WARN

## 部署说明

### 后端部署
- **打包方式**: Maven瘦包 (依赖分离到lib目录)
- **主类**: com.gezishan.magicfeather.MagicFeatherApplication
- **环境配置**: 通过 spring.profiles.active 切换 dev/prod

### 前端部署
- **构建产物**: dist/ 目录
- **静态资源**: 可部署到Nginx或CDN
- **路由模式**: History模式 (需要服务器配置)

## 依赖服务

### 必需服务
- MySQL数据库
- Redis缓存服务
- 阿里云OSS对象存储
- SMTP邮件服务

### 可选服务
- Nginx反向代理
- 日志收集系统

## 项目特色

1. **自研绘图引擎**: Rainbow是完全自主开发的Canvas绘图引擎
2. **前后端分离**: 清晰的架构边界，便于独立开发和部署
3. **完整的用户系统**: 注册、登录、权限、等级、积分等
4. **文档管理**: 支持目录组织、回收站、批量操作
5. **实时保存**: 编辑器支持自动保存和页面卸载提示
6. **云存储**: 集成阿里云OSS，支持文件上传
7. **邮件验证**: 注册时邮箱验证码验证
8. **国密支持**: 集成Bouncy Castle，支持国密算法

## 待优化项

1. **协作功能**: Document表中有isCooperation字段，但协作功能尚未完全实现
2. **收藏功能**: Document表中有isCollection字段，收藏功能可能需要完善
3. **标签系统**: Document表中有label字段，标签功能可能需要增强
4. **资源管理**: Resource实体的具体用途需要进一步明确
5. **性能优化**: 大文档的加载和保存性能优化
6. **移动端适配**: 当前主要面向桌面端，移动端体验可优化

## 开发建议

### 启动顺序
1. 启动MySQL数据库
2. 启动Redis服务
3. 启动后端Spring Boot应用
4. 启动前端开发服务器 `npm run dev`

### 调试技巧
- 后端日志级别设置为DEBUG可查看详细SQL
- 前端使用Vue DevTools调试状态
- 使用浏览器Network面板查看API请求

### 代码风格
- 后端使用Lombok简化代码
- 前端使用TypeScript增强类型安全
- 使用unplugin-auto-import自动导入Vue API
