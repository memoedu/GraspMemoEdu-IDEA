## 合并前验证

向 `main` 的改动通过 PR 提交。执行 `python .github/ci/check_public_config.py` 校验配置示例与文档引用。插件编译和 Java 桥接测试在源仓执行。 仅在当前候选提交的 GitHub Actions 检查 `pr-gate` 成功、没有冲突或有效的变更请求时合并。更新候选提交后重新验证。
