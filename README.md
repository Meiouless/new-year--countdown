# New Year Countdown

一个从零开始的 Python 小项目：显示距离下一年 1 月 1 日还有多久，并送出一句随机新年祝福。

## 运行

```bash
python3 main.py --name Qiu
```

也可以指定时区：

```bash
python3 main.py --name Qiu --timezone Asia/Shanghai
```

## 测试

```bash
python3 -m unittest discover -s tests -v
```

## GitHub Actions

推送到 GitHub 后，`.github/workflows/tests.yml` 会在每次 push 和 pull request 时自动运行测试。
