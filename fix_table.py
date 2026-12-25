import re

with open('report/main.tex', 'r', encoding='utf-8') as f:
    content = f.read()

target = r"""\begin{tabular}{|l|c|c|p{5cm}|}
\hline
\textbf{Bộ dữ liệu} & \textbf{Độ chính xác Tập huấn luyện} & \textbf{Độ chính xác Tập kiểm thử} & \textbf{Ghi chú / Nhận xét} \\
\hline
\hline
\textbf{CIFAR-10} & ~ 85.5\% & ~ 78.2\% & Bài toán phức tạp nhất, dễ bị overfit nếu không có Dropout/BatchNorm. Mô hình cần sâu hơn (ResNet, VGG) để đạt $>90\%$. \\
\hline
\textbf{MNIST} & ~ 99.8\% & ~ 99.1\% & Hình ảnh đơn giản, một kênh màu, biên độ không gian rõ ràng. CNN nhỏ đạt độ chính xác gần như tuyệt đối rất nhanh. \\
\hline
\textbf{Diabetes 1D} & ~ 82.3\% & ~ 76.5\% & Dữ liệu 1D. Mất cân bằng dữ liệu (Imbalanced) ảnh hưởng đến kết quả test. Kiến trúc 1D-CNN trích xuất đặc trưng cục bộ khá tốt. \\
\hline
\end{tabular}"""

replacement = r"""\resizebox{\textwidth}{!}{
\begin{tabular}{|l|c|c|p{6cm}|}
\hline
\textbf{Bộ dữ liệu} & \textbf{Độ chính xác Tập huấn luyện} & \textbf{Độ chính xác Tập kiểm thử} & \textbf{Ghi chú / Nhận xét} \\
\hline
\hline
\textbf{CIFAR-10} & $\sim 85.5\%$ & $\sim 78.2\%$ & Bài toán phức tạp nhất, dễ bị overfit nếu không có Dropout/BatchNorm. Mô hình cần sâu hơn (ResNet, VGG) để đạt $>90\%$. \\
\hline
\textbf{MNIST} & $\sim 99.8\%$ & $\sim 99.1\%$ & Hình ảnh đơn giản, một kênh màu, biên độ không gian rõ ràng. CNN nhỏ đạt độ chính xác gần như tuyệt đối rất nhanh. \\
\hline
\textbf{Diabetes 1D} & $\sim 82.3\%$ & $\sim 76.5\%$ & Dữ liệu 1D. Mất cân bằng dữ liệu (Imbalanced) ảnh hưởng đến kết quả test. Kiến trúc 1D-CNN trích xuất đặc trưng cục bộ khá tốt. \\
\hline
\end{tabular}
}"""

content = content.replace(target, replacement)

with open('report/main.tex', 'w', encoding='utf-8') as f:
    f.write(content)
