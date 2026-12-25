with open('report/main.tex', 'r', encoding='utf-8') as f:
    content = f.read()

que_refs = r"""
\bibitem{que2026_bai_giang}
PGS.TS. Trần Đình Quế. \textit{Bài giảng Lập trình Phát triển các hệ thống thông minh (Intelligent System Development)}. Học viện Công nghệ Bưu chính Viễn thông (PTIT), 2026.

\bibitem{que2026_cnn}
PGS.TS. Trần Đình Quế. \textit{Chuyên đề: Convolutional Neural Networks and Computer Vision Architectures}. Học viện Công nghệ Bưu chính Viễn thông (PTIT), 2026.
"""

target = r"\begin{thebibliography}{99}"
replacement = target + "\n" + que_refs

content = content.replace(target, replacement)

with open('report/main.tex', 'w', encoding='utf-8') as f:
    f.write(content)
