with open('report/main.tex', 'r', encoding='utf-8') as f:
    content = f.read()

new_bibitems = r"""
\bibitem{turing1950}
Alan M. Turing. \textit{Computing Machinery and Intelligence}. Mind, 59(236), 433–460, 1950.

\bibitem{mcculloch1943}
Warren S. McCulloch và Walter Pitts. \textit{A logical calculus of the ideas immanent in nervous activity}. The bulletin of mathematical biophysics, 5(4), 115-133, 1943.

\bibitem{rosenblatt1958}
Frank Rosenblatt. \textit{The perceptron: a probabilistic model for information storage and organization in the brain}. Psychological review, 65(6), 386, 1958.

\bibitem{minsky1969}
Marvin Minsky và Seymour Papert. \textit{Perceptrons: An Introduction to Computational Geometry}. MIT press, 1969.

\bibitem{rumelhart1986}
David E. Rumelhart, Geoffrey E. Hinton, và Ronald J. Williams. \textit{Learning representations by back-propagating errors}. Nature, 323(6088), 533-536, 1986.

\bibitem{krizhevsky2012}
Alex Krizhevsky, Ilya Sutskever, và Geoffrey E. Hinton. \textit{ImageNet classification with deep convolutional neural networks}. Communications of the ACM, 60(6), 84-90, 2012.

\bibitem{resnet2016}
Kaiming He, Xiangyu Zhang, Shaoqing Ren, và Jian Sun. \textit{Deep residual learning for image recognition}. Trong Proceedings of the IEEE conference on computer vision and pattern recognition, trang 770-778, 2016.

\bibitem{lstm1997}
Sepp Hochreiter và Jürgen Schmidhuber. \textit{Long short-term memory}. Neural computation, 9(8), 1735-1780, 1997.
"""

target = r"\begin{thebibliography}{99}"
replacement = target + "\n" + new_bibitems

content = content.replace(target, replacement)

with open('report/main.tex', 'w', encoding='utf-8') as f:
    f.write(content)
