断云录 · 卷一 网页版（可安装、可离线）
========================================

本目录是可直接部署的网页版构建（Godot 4.7.2 Web，单线程，PWA）。
包含 Service Worker 离线缓存与桌面图标清单，联网加载过一次后即可离线游玩。

文件
----
index.html                  入口页面
index.js                    引擎脚本
index.wasm                  Godot Web 运行时（约 39 MB，gzip 后约 10 MB）
index.pck                   游戏数据（字体、美术、音频）
index.manifest.json         PWA 清单（名称、横屏、图标、配色）
index.service.worker.js     离线缓存脚本
index.offline.html          离线提示页
index.144x144.png 等       图标
index.audio.*.worklet.js    音频工作线程
serve.py / serve.bat        本机试玩服务器
serve-phone.bat             同一 Wi-Fi 下用手机试玩
wuxia-web-build.zip         同级目录下的整包压缩文件，用于上传托管

一、在手机上离线玩（推荐：部署到 HTTPS 静态托管）
------------------------------------------------
离线缓存（Service Worker）只在 HTTPS 或 localhost 下生效，普通 http://IP 不行。
1. 把本目录全部文件上传到任意 HTTPS 静态托管，保持 index.html 位于该目录根部。
   常见选择：Cloudflare Pages（直接拖入文件夹或上传 zip）、GitHub Pages、
   Netlify Drop、Vercel、对象存储静态网站、自有 Nginx（配 HTTPS）。
   上传 itch.io 时可直接提交同级目录的 wuxia-web-build.zip（HTML5 项目）。
2. 手机浏览器打开 https://你的域名/index.html，等待进入标题画面（首次需联网下载约 10 MB）。
3. 安装到桌面：
   - Android（Chrome / Edge）：右上角菜单 →「添加到主屏幕」或「安装应用」。
   - iPhone（Safari）：分享按钮 →「添加到主屏幕」。
4. 之后从桌面图标或原网址打开即可。断网时也能进入并游玩；离线时首次打开
   若缓存尚未完成，会看到中文离线提示页，联网重新加载一次即可。
5. 存档在浏览器本地（IndexedDB），与域名绑定；清除站点数据会丢失存档。

二、同一 Wi-Fi 下先在手机上试玩（无需公网，但不支持离线安装）
------------------------------------------------------------
1. 电脑上双击 serve-phone.bat，窗口会显示「手机访问（同一 Wi-Fi）」地址。
2. Windows 防火墙弹窗时勾选“专用网络”并允许访问。
3. 手机连接同一 Wi-Fi，浏览器打开显示的 http://<电脑IP>:8765/index.html，建议横屏。
4. 此方式依赖电脑开机且同网；要离线装到桌面请用第一种方式。

三、电脑本机试玩
----------------
双击 serve.bat，会自动打开 http://127.0.0.1:8765/index.html。
（localhost 属于安全上下文，本机也可以体验离线缓存。）

四、手机操作
------------
横屏：安装到桌面的 PWA 按清单以横屏启动；浏览器里竖屏打开会显示「请将手机横过来」，
     转到横屏即可（也可点「以竖屏继续」）。安卓 Chrome 首次点按还会尝试全屏并锁定横屏。
探索：左下方向键行走，右下「交互 / 任务 / 地图」按钮。
剧情：点击屏幕任意处或「继续」推进；选项与按钮直接点按。
战斗：点动作按钮排入指令，点敌方格选目标，点头像切换侠客。
存档：保存在浏览器本地（IndexedDB），清除站点数据会丢失存档。

五、版本更新
------------
每次重新导出都会生成新的缓存版本号。部署新版后，手机联网打开一次并关闭
所有该站点的标签/应用，再次打开即使用新版；如仍旧，可在浏览器里刷新一次。

六、重新导出
------------
源码在 D:\GAMES\wuxia-tactics\prototype（分支 master），导出预设为 Web（已启用 PWA）。
构建脚本（需要已安装 Godot 4.7.2 导出模板）：
  python tools\export_web.py [输出目录]
脚本会调用 Godot 导出、把 index.wasm / index.pck 加入 Service Worker 预缓存、
补全 PWA 清单并生成 zip。默认输出目录为 D:\GAMES\wuxia-web-build。

字体
----
界面字体为霞鹜文楷（LXGW WenKai）子集，SIL Open Font License 1.1，
许可全文见源码 prototype/assets/fonts/OFL.txt。
