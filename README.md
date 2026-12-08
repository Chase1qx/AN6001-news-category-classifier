# News Category Classifier

A minimal Gradio application that classifies a news headline as `COMEDY`
or `CRIME`. The model follows the final deployment workflow in the Week 5
Text Analytics notebook.

## Model

- Input: news headline
- Output: `COMEDY` or `CRIME`
- Vectorizer: `CountVectorizer`
- Classifier: `LogisticRegression`
- Evaluation data: 6,849 unique headlines after removing missing values and
  duplicate headlines
- Holdout Accuracy: 94.60%
- Holdout Macro F1: 94.43%

The deployed model uses the same training split and random seed as the
notebook (`test_size=0.2`, `random_state=1`, `stratify=y`).

## Files

| File | Purpose |
|---|---|
| `app.py` | Gradio interface and prediction function |
| `model.pkl` | Saved Logistic Regression classifier |
| `vectorizer.pkl` | Fitted CountVectorizer |
| `requirements.txt` | Exact Python dependencies |
| `README.md` | Local setup and deployment instructions |
| `.gitignore` | Prevents local caches and virtual environments from being committed |

## Run Locally

Use Python 3.10 or newer.

### Windows PowerShell

```powershell
cd "C:\Users\Lenovo\Desktop\研究生\NTU\第2学期\商业AI与大数据\Week 5\Week 5_Ex\Gradio"
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python app.py
```

Open `http://127.0.0.1:7860` or `http://localhost:7860`.

To use another local port:

```powershell
$env:GRADIO_SERVER_PORT = "7861"
python app.py
```

### macOS or Linux

```bash
cd "/path/to/Week 5_Ex/Gradio"
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python app.py
```

### Quick model check

```powershell
$env:SELF_CHECK = "1"
python app.py
```

Expected output:

```text
SELF_CHECK_OK: <predicted category>
```

## Deploy to Render

1. Push this folder's contents to the root of a GitHub repository.
2. In Render, select **New > Web Service** and connect the repository.
3. Select **Python 3** as the runtime.
4. Enter:

   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `python app.py`

5. Leave the environment variables empty. No API key or external service is
   required.
6. Deploy and open the generated HTTPS URL.

Render supplies the `PORT` environment variable. `app.py` then listens on
`0.0.0.0` and the assigned port. Local runs use `127.0.0.1`.

## Limitations

- The model only predicts `COMEDY` and `CRIME`.
- It was trained on news headlines, not full article bodies.
- The result is a statistical prediction, not a factual classification.
- Model artifacts must be replaced together if the vectorizer or classifier
  is retrained.
- `scikit-learn` is pinned because joblib model files must be loaded by a
  compatible library version.

---

# 新闻类别分类应用

这是一个最小化的 Gradio 应用，根据新闻标题预测类别：

- `COMEDY`：喜剧类
- `CRIME`：犯罪类

项目与 Week 5 Text Analytics Notebook 最后的部署流程保持一致。

## 模型信息

- 输入：新闻标题
- 输出：`COMEDY` 或 `CRIME`
- 文本向量方法：`CountVectorizer`
- 分类模型：`LogisticRegression`
- 数据：删除缺失值和重复标题后共 6,849 条
- 留出集准确率：94.60%
- 留出集 Macro F1：94.43%

训练参数与 Notebook 一致：`test_size=0.2`、`random_state=1`、
`stratify=y`。

## 文件说明

| 文件 | 用途 |
|---|---|
| `app.py` | Gradio 页面与预测函数 |
| `model.pkl` | 已训练的 Logistic Regression 模型 |
| `vectorizer.pkl` | 已拟合的 CountVectorizer |
| `requirements.txt` | 固定版本的 Python 依赖 |
| `README.md` | 本地运行与部署说明 |
| `.gitignore` | 防止提交虚拟环境和缓存文件 |

## 本地运行

建议使用 Python 3.10 或更高版本。

### Windows PowerShell

```powershell
cd "C:\Users\Lenovo\Desktop\研究生\NTU\第2学期\商业AI与大数据\Week 5\Week 5_Ex\Gradio"
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python app.py
```

在浏览器打开 `http://127.0.0.1:7860` 或 `http://localhost:7860`。

如需更换本地端口：

```powershell
$env:GRADIO_SERVER_PORT = "7861"
python app.py
```

### macOS 或 Linux

```bash
cd "/path/to/Week 5_Ex/Gradio"
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python app.py
```

### 模型快速检查

```powershell
$env:SELF_CHECK = "1"
python app.py
```

显示 `SELF_CHECK_OK` 表示模型和向量器可以正常加载及预测。

## 部署到 Render

1. 将当前 Gradio 文件夹中的全部文件上传到 GitHub 仓库根目录。
2. 在 Render 中选择 **New > Web Service**，连接该仓库。
3. 运行时选择 **Python 3**。
4. 填写：

   - **Build Command：** `pip install -r requirements.txt`
   - **Start Command：** `python app.py`

5. 不需要配置 API Key 或其他环境变量。
6. 完成部署后，打开 Render 提供的 HTTPS 地址即可使用。

Render 会自动提供 `PORT` 环境变量，`app.py` 会监听 `0.0.0.0` 和平台分配的
端口；本地运行时则使用 `127.0.0.1`。

## 使用限制

- 模型只支持 `COMEDY` 和 `CRIME` 两个类别。
- 模型使用新闻标题训练，不分析完整文章正文。
- 输出是统计预测，不应当作事实判断。
- 重新训练模型时，`model.pkl` 和 `vectorizer.pkl` 必须成对替换。
- `scikit-learn` 使用固定版本，以避免 joblib 模型的版本兼容问题。
