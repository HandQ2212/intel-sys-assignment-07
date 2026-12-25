import re

with open('report/main.tex', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Add GitHub link to the intro
intro_target = r"(\section{Giới thiệu chung về Bài tập lớn})"
intro_replacement = r"\1\n\n\\textbf{Mã nguồn dự án (Source Code):}\nToàn bộ mã nguồn, tài liệu và cấu hình triển khai của dự án được công khai tại repository: \\url{https://github.com/HandQ2212/intel-sys-assignment-07}\n"
content = re.sub(intro_target, intro_replacement, content, count=1)

# 2. Replace CIFAR-10 link
content = content.replace(r"\url{https://www.cs.toronto.edu/~kriz/cifar.html}", r"\url{https://www.kaggle.com/datasets/ayush1220/cifar10}")

# 3. Replace MNIST link
content = content.replace(r"\url{http://yann.lecun.com/exdb/mnist/}", r"\url{https://www.kaggle.com/datasets/alexandrelemercier/400k-augmented-mnist-extended-handwritten-digits}")

# 4. Replace Diabetes links (they might already be Kaggle, but let's check)
# Current: https://www.kaggle.com/uciml/pima-indians-diabetes-database
content = content.replace(r"\url{https://www.kaggle.com/uciml/pima-indians-diabetes-database}", r"\url{https://www.kaggle.com/datasets/alexteboul/diabetes-health-indicators-dataset}")

# 5. RNN AMZN Stock
# Current: Tải về từ Yahoo Finance / Kaggle.
content = content.replace(r"Tải về từ Yahoo Finance / Kaggle.", r"\url{https://www.kaggle.com/datasets/henryshan/amazon-com-inc-amzn}")

# 6. RNN Gold
# Current: Dữ liệu giao dịch vàng giao ngay (XAU/USD) từ Investing.com.
content = content.replace(r"Dữ liệu giao dịch vàng giao ngay (XAU/USD) từ Investing.com.", r"\url{https://www.kaggle.com/datasets/lbronchal/gold-and-silver-prices-dataset}")

# 7. RNN Silver
# Current: Lấy từ LBMA (London Bullion Market Association) hoặc Quandl.
content = content.replace(r"Lấy từ LBMA (London Bullion Market Association) hoặc Quandl.", r"\url{https://www.kaggle.com/datasets/lbronchal/gold-and-silver-prices-dataset}")

with open('report/main.tex', 'w', encoding='utf-8') as f:
    f.write(content)

