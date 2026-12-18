# Contributing to 3D-Printed-Cycloidal-Drive-V2 / 参与贡献指南

感谢你关注并参与 **3D 打印机器人摆线轮减速器 V2 (225:1 双摆线关节执行器)**（MOOC2.AI · 墨刻具身工场 · 张工的车库开源生态）的共建！  
Thank you for contributing to **3D-Printed Cycloidal Drive V2 (225:1 Double-Cycloidal Actuator)**!

## 如何参与贡献 / How to Contribute
1. **反馈问题与改进建议 (Issues)**：欢迎使用仓库内置的 Issue 模板反馈 3D 模型公差、BOM 勘误、电路接线或固件/上位机 Bug。
2. **提交代码或文档改进 (Pull Requests)**：
   - Fork 本仓库并创建特性分支（如 `git checkout -b fix/wiring-docs`）。
   - 修改 CAD 模型时，请保持 SolidWorks 装配体（`.SLDASM`）对子零件（`.SLDPRT`）的相对引用路径有效，并同步提供通用格式（`.STEP` / `.STL`）。
   - 提交固件或脚本前，请确认**不包含**个人 Wi-Fi SSID/密码、本地绝对路径或临时缓存文件（`~$*`、`__pycache__`）。
   - 如修改核心功能或硬件参数，请同步更新 `README.md` 与 `README_EN.md`。

## 开源协议 / License
提交至本仓库的原创贡献默认遵循本项目当前采用的 **Apache-2.0** 开源许可证（详见 [`LICENSE`](./LICENSE)）。  
By submitting contributions to this repository, you agree to license them under the project's **Apache-2.0** license (see [`LICENSE`](./LICENSE)).
