import re

with open('report/main.tex', 'r', encoding='utf-8') as f:
    content = f.read()

references_content = r"""
\newpage
\addcontentsline{toc}{section}{Tài liệu tham khảo}
\begin{thebibliography}{99}

\bibitem{goodfellow2016deep}
Ian Goodfellow, Yoshua Bengio, và Aaron Courville. \textit{Deep Learning}. MIT Press, 2016. \url{http://www.deeplearningbook.org}

\bibitem{chollet2017deep}
François Chollet. \textit{Deep Learning with Python}. Manning Publications, 2017.

\bibitem{fastapi_docs}
Sebastián Ramírez. \textit{FastAPI Documentation}. Truy cập tại: \url{https://fastapi.tiangolo.com/}

\bibitem{pytorch_docs}
PyTorch Foundation. \textit{PyTorch Official Documentation}. Truy cập tại: \url{https://pytorch.org/docs/stable/index.html}

\bibitem{keras_docs}
Keras Team. \textit{Keras: The Python Deep Learning library}. Truy cập tại: \url{https://keras.io/}

\bibitem{sklearn_docs}
Scikit-learn Developers. \textit{Scikit-learn: Machine Learning in Python}. Truy cập tại: \url{https://scikit-learn.org/stable/}

\bibitem{cifar10}
Alex Krizhevsky. \textit{Learning Multiple Layers of Features from Tiny Images} (CIFAR-10 Dataset). Khoa Khoa học Máy tính, Đại học Toronto, 2009. \url{https://www.cs.toronto.edu/~kriz/cifar.html}

\bibitem{mnist}
Yann LeCun, Corinna Cortes, và Christopher J.C. Burges. \textit{The MNIST Database of handwritten digits}. \url{http://yann.lecun.com/exdb/mnist/}

\bibitem{kaggle_datasets}
Các tập dữ liệu công khai trên Kaggle: Diabetes Health Indicators, Vietnam Housing, Women's E-Commerce Clothing Reviews, Amazon Stock Price, Gold and Silver Prices. Truy cập tại: \url{https://www.kaggle.com/}

\bibitem{render_docs}
Render Team. \textit{Render Documentation: Web Services}. Truy cập tại: \url{https://render.com/docs/web-services}

\end{thebibliography}

\end{document}
"""

content = content.replace(r"\end{document}", references_content)

with open('report/main.tex', 'w', encoding='utf-8') as f:
    f.write(content)
