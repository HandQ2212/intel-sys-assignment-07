#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import re

header_part = r"""\documentclass[12pt,a4paper,oneside]{article}

\usepackage[utf8]{inputenc}
\usepackage[T5]{fontenc}
\usepackage[vietnamese]{babel}

\usepackage{amsmath, amssymb, amsthm, mathtools}
\usepackage{graphicx}
\usepackage{xcolor}
\usepackage{booktabs, multirow, makecell, tabularx, longtable, array}
\usepackage{geometry}
\geometry{
    a4paper,
    left=30mm,   % Lề đóng quyển chuẩn đồ án PTIT / Bộ GD&ĐT
    right=20mm,
    top=25mm,
    bottom=25mm
}
\usepackage{fancyhdr}
\usepackage{titlesec}
\usepackage{enumitem}
\usepackage{listings}
\usepackage{tcolorbox}
\tcbuselibrary{breakable}
\usepackage{float}
\usepackage[unicode]{hyperref}
\usepackage{tikz}
\usetikzlibrary{shapes,arrows,positioning,fit,backgrounds,calc}
\usepackage{setspace}
\usepackage{tocloft}

\graphicspath{{./}{figures/}}

\hypersetup{
    colorlinks=true,
    linkcolor=blue!75!black,
    citecolor=red!75!black,
    urlcolor=teal!80!black,
    pdfstartview={FitH}
}

% Định dạng dãn dòng và thụt đầu dòng chuẩn học thuật
\linespread{1.18}
\setlength{\parindent}{0.8cm}
\setlength{\parskip}{4pt}

% Header và Footer
\setlength{\headheight}{16pt}
\pagestyle{fancy}
\fancyhf{}
\fancyhead[L]{\color{black}\footnotesize\textit{Học viện Công nghệ Bưu chính Viễn thông}}
\fancyhead[R]{\color{black}\footnotesize\textit{Báo cáo Bài tập lớn 07 -- LTHTTM}}
\fancyfoot[C]{\color{black}\thepage}
\renewcommand{\headrulewidth}{0.5pt}
\renewcommand{\footrulewidth}{0.3pt}

% Cấu hình listings cho code Python
\lstset{
    language=Python,
    basicstyle=\ttfamily\footnotesize,
    keywordstyle=\color{blue!80!black}\bfseries,
    commentstyle=\color{green!50!black}\itshape,
    stringstyle=\color{red!70!black},
    numbers=left,
    numberstyle=\tiny\color{gray},
    stepnumber=1,
    numbersep=8pt,
    backgroundcolor=\color{gray!5},
    frame=single,
    rulecolor=\color{gray!30},
    breaklines=true,
    breakatwhitespace=true,
    showstringspaces=false,
    tabsize=4
}

% Định dạng tiêu đề cho cấu trúc Đóng quyển
\titleformat{\section}
    {\clearpage\Large\bfseries\color{blue!85!black}}
    {CHƯƠNG \thesection:}{0.5em}{}[\titlerule]
\titleformat{\subsection}
    {\normalsize\bfseries\color{cyan!75!black}}
    {\thesubsection}{1em}{}
\titleformat{\subsubsection}
    {\small\bfseries\color{black}}
    {\thesubsubsection}{1em}{}

% Cấu hình tocloft cho Mục lục chuẩn quyển
\renewcommand{\cftsecpresnum}{Chương~}
\renewcommand{\cftsecaftersnum}{:}
\setlength{\cftsecnumwidth}{6.2em}

\newtcolorbox{mybox}[1]{
    colback=blue!5!white,
    colframe=blue!75!black,
    fonttitle=\bfseries,
    title=#1,
    arc=1mm,
    breakable
}

% Môi trường updated: Bôi đỏ toàn bộ chữ, công thức, mã nguồn, bảng biểu và mục lục
\newenvironment{updated}{%
    \par\begingroup\color{red}%
    \setlength{\emergencystretch}{1em}%
    \renewcommand{\normalcolor}{\color{red}}%
    \let\originaladdcontentsline\addcontentsline
    \renewcommand{\addcontentsline}[3]{%
        \originaladdcontentsline{##1}{##2}{\protect\textcolor{red}{##3}}}%
    \hypersetup{linkcolor=red,citecolor=red,urlcolor=red}%
    \titleformat{\section}{\clearpage\Large\bfseries\color{red}}{CHƯƠNG \thesection:}{0.5em}{}[\titlerule]%
    \titleformat{\subsection}{\normalsize\bfseries\color{red}}{\thesubsection}{1em}{}%
    \titleformat{\subsubsection}{\small\bfseries\color{red}}{\thesubsubsection}{1em}{}%
    \lstset{basicstyle=\ttfamily\footnotesize\color{red},
        keywordstyle=\color{red}\bfseries,commentstyle=\color{red}\itshape,
        stringstyle=\color{red},numberstyle=\tiny\color{red},rulecolor=\color{red}}%
}{\par\endgroup}

\begin{document}

% -------------------------------------------------------------------
% TRANG BÌA CHÍNH (BÌA NGOÀI)
% -------------------------------------------------------------------
\hypersetup{pageanchor=false}
\begin{titlepage}
    \begin{tikzpicture}[remember picture, overlay]
        \draw[line width=2.2pt, color=black]
            ([xshift=15mm, yshift=-15mm]current page.north west)
            rectangle
            ([xshift=-15mm, yshift=15mm]current page.south east);
        \draw[line width=0.8pt, color=black]
            ([xshift=17.5mm, yshift=-17.5mm]current page.north west)
            rectangle
            ([xshift=-17.5mm, yshift=17.5mm]current page.south east);
    \end{tikzpicture}

    \centering
    \vspace*{0.2cm}
    {\large \textbf{HỌC VIỆN CÔNG NGHỆ BƯU CHÍNH VIỄN THÔNG}}\\[0.25cm]
    {\large \textbf{KHOA CÔNG NGHỆ THÔNG TIN 1}}\\[0.2cm]
    \rule{5cm}{1pt}\\[0.7cm]

    \begin{center}
        \IfFileExists{figures/logo_ptit.png}{%
            \includegraphics[width=3.4cm, height=4.2cm, keepaspectratio]{figures/logo_ptit.png}
        }{%
            \begin{tcolorbox}[colback=red!5!white, colframe=red!75!black, width=3.8cm, height=3.8cm, arc=2mm, halign=center, valign=center]
                \Large \textbf{\color{red!80!black}PTIT}\\[0.1cm]
                \footnotesize \textbf{\color{black}LOGO}
            \end{tcolorbox}
        }
    \end{center}

    \vspace{0.4cm}

    {\Large \textbf{BÁO CÁO BÀI TẬP LỚN (ASSIGNMENT 07)}}\\[0.3cm]
    {\large \textbf{MÔN HỌC: PHÁT TRIỂN CÁC HỆ THỐNG THÔNG MINH}}\\[0.4cm]
    {\large \textbf{ĐỀ TÀI: TRIỂN KHAI CÁC MÔ HÌNH TRÍ TUỆ NHÂN TẠO VÀ NGHIÊN CỨU HỆ ĐA AGENT}}\\[0.6cm]

    \begin{flushleft}
        \hspace{1.6cm}
        \begin{tabular}{p{5.5cm} p{0.5cm} l}
            \textbf{Giảng viên hướng dẫn} & : & \textbf{PGS.TS. Trần Đình Quế} \\[0.3cm]
            \textbf{Lớp}                  & : & \textbf{D23CTPM01} \\[0.3cm]
            \textbf{Nhóm học phần}        & : & \textbf{CT01} \\[0.3cm]
            \textbf{Sinh viên thực hiện}  & : & \textbf{Nguyễn Nam Hải} \\[0.3cm]
            \textbf{Mã sinh viên}         & : & \textbf{B23DCCN277} \\[0.3cm]
        \end{tabular}
    \end{flushleft}

    \vfill
    {\large \textbf{Hà Nội -- 2026}}
    \vspace*{0.2cm}
\end{titlepage}

% -------------------------------------------------------------------
% DANH MỤC THUẬT NGỮ VÀ TỪ VIẾT TẮT
% -------------------------------------------------------------------
\clearpage
\hypersetup{pageanchor=true}
\pagenumbering{roman}
\setcounter{page}{1}

\section*{DANH MỤC THUẬT NGỮ VÀ TỪ VIẾT TẮT}
\phantomsection
\addcontentsline{toc}{section}{Danh mục thuật ngữ và từ viết tắt}

\begin{table}[H]
\centering\small
\begin{tabularx}{\linewidth}{p{2.5cm}p{6.0cm}X}
\toprule
\textbf{Ký hiệu} & \textbf{Thuật ngữ tiếng Anh} & \textbf{Ý nghĩa / Giải thích tiếng Việt}\\
\midrule
\textbf{AI} & Artificial Intelligence & Trí tuệ nhân tạo\\
\textbf{ML} & Machine Learning & Học máy\\
\textbf{DL} & Deep Learning & Học sâu\\
\textbf{ANN} & Artificial Neural Network & Mạng nơ-ron nhân tạo\\
\textbf{CNN} & Convolutional Neural Network & Mạng nơ-ron tích chập\\
\textbf{RNN} & Recurrent Neural Network & Mạng nơ-ron hồi quy\\
\textbf{LSTM} & Long Short-Term Memory & Mạng bộ nhớ dài--ngắn hạn\\
\textbf{GRU} & Gated Recurrent Unit & Khối hồi quy có cổng\\
\textbf{MLP} & Multilayer Perceptron & Mạng nơ-ron đa tầng truyền thẳng\\
\textbf{NLP} & Natural Language Processing & Xử lý ngôn ngữ tự nhiên\\
\textbf{LLM} & Large Language Model & Mô hình ngôn ngữ lớn\\
\textbf{MAS} & Multi-Agent System & Hệ multi agent (Hệ đa Agent)\\
\textbf{BDI} & Belief--Desire--Intention & Kiến trúc Niềm tin -- Mong muốn -- Ý định\\
\textbf{MARL} & Multi-Agent Reinforcement Learning & Học củng cố multi agent\\
\textbf{CTDE} & Centralized Training, Decentralized Execution & Huấn luyện tập trung, thực thi phân tán\\
\textbf{MADDPG} & Multi-Agent Deep Deterministic Policy Gradient & Thuật toán DDPG multi agent\\
\textbf{FIPA} & Foundation for Intelligent Physical Agents & Hiệp hội chuẩn hóa Agent quốc tế\\
\textbf{ACL} & Agent Communication Language & Ngôn ngữ giao tiếp Agent\\
\textbf{CNP} & Contract Net Protocol & Giao thức đấu thầu hợp đồng phân công việc\\
\textbf{API} & Application Programming Interface & Giao diện lập trình ứng dụng\\
\textbf{REST} & Representational State Transfer & Phong cách kiến trúc dịch vụ mạng\\
\textbf{JSON} & JavaScript Object Notation & Định dạng trao đổi dữ liệu có cấu trúc\\
\textbf{MLOps} & Machine Learning Operations & Quy trình vận hành và triển khai học máy\\
\textbf{MSE} & Mean Squared Error & Sai số bình phương trung bình\\
\textbf{MAE} & Mean Absolute Error & Sai số tuyệt đối trung bình\\
\textbf{RMSE} & Root Mean Squared Error & Căn bậc hai sai số bình phương trung bình\\
\textbf{TF--IDF} & Term Frequency -- Inverse Document Frequency & Tần suất từ -- nghịch đảo tần suất tài liệu\\
\textbf{SGD} & Stochastic Gradient Descent & Hạ gradient ngẫu nhiên\\
\textbf{ReLU} & Rectified Linear Unit & Đơn vị kích hoạt chỉnh lưu tuyến tính\\
\textbf{SVM} & Support Vector Machine & Máy vector hỗ trợ\\
\bottomrule
\end{tabularx}
\end{table}

% -------------------------------------------------------------------
% MỤC LỤC, DANH MỤC BẢNG, DANH MỤC HÌNH
% -------------------------------------------------------------------
\clearpage
\phantomsection
\addcontentsline{toc}{section}{Mục lục}
\tableofcontents

\clearpage
\phantomsection
\addcontentsline{toc}{section}{Danh mục bảng}
\listoftables

\clearpage
\phantomsection
\addcontentsline{toc}{section}{Danh mục hình vẽ}
\listoffigures

% -------------------------------------------------------------------
% BẮT ĐẦU PHẦN NỘI DUNG CHÍNH (ĐÁNH SỐ TRANG Ả RẬP)
% -------------------------------------------------------------------
\clearpage
\pagenumbering{arabic}
\setcounter{page}{1}

"""

footer_part = r"""
% -------------------------------------------------------------------
% KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN
% -------------------------------------------------------------------
\clearpage
\section*{KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN}
\phantomsection
\addcontentsline{toc}{section}{KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN}

\subsection*{1. Kết luận và Các kết quả đạt được}
Báo cáo Bài tập lớn số 07 của học phần \textit{"Phát triển các hệ thống thông minh"} đã hoàn thành toàn diện các mục tiêu nghiên cứu lý thuyết, thực nghiệm thuật toán, triển khai hệ thống phần mềm và nghiên cứu mở rộng kiến trúc Hệ Đa Agent theo đúng chuẩn mực của một quyển báo cáo chuyên ngành. Các kết quả cụ thể bao gồm:
\begin{enumerate}
    \item \textbf{Hệ thống hóa lịch sử và cơ sở tri thức AI (Chương 1):} Tái hiện bức tranh toàn cảnh hơn 70 năm phát triển của AI qua các thời kỳ then chốt, chỉ ra nguyên nhân của hai Mùa đông AI, sự bùng nổ của Học sâu và phân tích bước chuyển dịch tất yếu từ mô hình dự đoán thụ động sang Hệ thống Agent tự chủ (Agentic AI).
    \item \textbf{Thực nghiệm liêm chính và kiểm soát rò rỉ dữ liệu (Chương 2):} Cài đặt ba thuật toán học máy nền tảng (Hồi quy Logistic, Hồi quy Tuyến tính, MLP) trên ba nền tảng (NumPy from scratch, Keras, PyTorch). Phát hiện và chỉ ra giải pháp triệt để cho các lỗi rò rỉ nhãn (biến \texttt{glyhb} trong bộ dữ liệu Diabetes), rò rỉ tiền xử lý TF--IDF trong bộ dữ liệu Ecommerce Reviews, và thiết lập quy trình thực nghiệm có thể tái lập (Reproducible ML Workflow).
    \item \textbf{Làm chủ kỹ thuật Học sâu thị giác và chuỗi thời gian (Chương 3 \& 4):} Nghiên cứu sâu sắc cơ sở toán học của phép tích chập, pooling và các khối ô nhớ tái phát (LSTM, GRU), giải quyết triệt để vấn đề biến mất gradient khi xử lý dữ liệu phức tạp.
    \item \textbf{Triển khai dịch vụ hoàn chỉnh chuẩn công nghiệp (Chương 5):} Xây dựng backend RESTful API hiệu năng cao với FastAPI, giao diện người dùng Web Canvas vẽ tay tương tác thời gian thực, đóng gói toàn diện bằng Docker và triển khai thành công bản Live Demo trên nền tảng đám mây Render, đồng thời khắc phục sự cố tương thích GPU/Metal trên macOS.
    \item \textbf{Nghiên cứu đột phá về Hệ Đa Agent (Chương 6):} Nghiên cứu toàn diện từ nền tảng lý thuyết trò chơi, cân bằng Nash, kiến trúc BDI, giao thức tương tác chuẩn FIPA Contract Net, học củng cố multi agent MARL/CTDE, đến phân loại 14 dạng lỗi hệ thống MAST. Đề xuất hoàn chỉnh kiến trúc 4 Agent chuyên biệt (Coordinator, Data Validator, Inference, Verification) với sơ đồ tuần tự, máy trạng thái FSM và hợp đồng thông điệp JSON có cấu trúc.
\end{enumerate}

\subsection*{2. Hướng phát triển và Mở rộng trong tương lai}
Để đưa hệ thống lên quy mô sản xuất công nghiệp lớn, dự án định hướng các hướng tiếp theo:
\begin{itemize}
    \item \textbf{Hiện thực hóa mã nguồn Hệ multi agent:} Lập trình triển khai thực tế 4 Agent đã đề xuất ở Chương 6 sử dụng các framework Agent hiện đại (như Microsoft AutoGen hoặc LangGraph) tích hợp trực tiếp vào FastAPI.
    \item \textbf{Tích hợp Khả năng Giải thích được (Explainable AI -- XAI):} Bổ sung module phân tích SHAP và Grad-CAM để trực quan hóa vùng đặc trưng mà mô hình CNN dựa vào khi đưa ra quyết định phân loại ảnh.
    \item \textbf{Tự động hóa MLOps và Điều phối Kubernetes:} Xây dựng CI/CD pipeline tự động với GitHub Actions, tích hợp hệ thống giám sát trôi dạt dữ liệu (Data Drift / Concept Drift) với Prometheus và Grafana trên hạ tầng Kubernetes.
\end{itemize}

% -------------------------------------------------------------------
% TÀI LIỆU THAM KHẢO
% -------------------------------------------------------------------
\clearpage
\phantomsection
\addcontentsline{toc}{section}{Tài liệu tham khảo}
\begin{thebibliography}{99}

\bibitem{que2026_bai_giang}
PGS.TS. Trần Đình Quế. \textit{Bài giảng Lập trình Phát triển các hệ thống thông minh (Intelligent System Development)}. Học viện Công nghệ Bưu chính Viễn thông (PTIT), 2026.

\bibitem{que2026_cnn}
PGS.TS. Trần Đình Quế. \textit{Chuyên đề: Convolutional Neural Networks and Computer Vision Architectures}. Học viện Công nghệ Bưu chính Viễn thông (PTIT), 2026.

\bibitem{turing1950}
Alan M. Turing. \textit{Computing Machinery and Intelligence}. Mind, 59(236), 433--460, 1950.

\bibitem{mcculloch1943}
Warren S. McCulloch và Walter Pitts. \textit{A logical calculus of the ideas immanent in nervous activity}. The Bulletin of Mathematical Biophysics, 5(4), 115--133, 1943.

\bibitem{dartmouth1955}
John McCarthy, Marvin L. Minsky, Nathaniel Rochester và Claude E. Shannon. \textit{A Proposal for the Dartmouth Summer Research Project on Artificial Intelligence}. Đề xuất ngày 31/8/1955. \url{https://www-formal.stanford.edu/jmc/history/dartmouth/dartmouth.html}

\bibitem{lighthill1973}
James Lighthill. \textit{Artificial Intelligence: A General Survey}. Trong \textit{Artificial Intelligence: a paper symposium}, Science Research Council, 1973.

\bibitem{mcdermott1982}
John McDermott. \textit{R1: A rule-based configurer of computer systems}. Artificial Intelligence, 19(1), 39--88, 1982.

\bibitem{rosenblatt1958}
Frank Rosenblatt. \textit{The perceptron: a probabilistic model for information storage and organization in the brain}. Psychological Review, 65(6), 386--408, 1958.

\bibitem{minsky1969}
Marvin Minsky và Seymour Papert. \textit{Perceptrons: An Introduction to Computational Geometry}. MIT Press, 1969.

\bibitem{rumelhart1986}
David E. Rumelhart, Geoffrey E. Hinton, và Ronald J. Williams. \textit{Learning representations by back-propagating errors}. Nature, 323(6088), 533--536, 1986.

\bibitem{lecun1998}
Yann LeCun, Léon Bottou, Yoshua Bengio và Patrick Haffner. \textit{Gradient-Based Learning Applied to Document Recognition}. Proceedings of the IEEE, 86(11), 2278--2324, 1998.

\bibitem{goodfellow2016deep}
Ian Goodfellow, Yoshua Bengio, và Aaron Courville. \textit{Deep Learning}. MIT Press, 2016. \url{http://www.deeplearningbook.org}

\bibitem{krizhevsky2012}
Alex Krizhevsky, Ilya Sutskever và Geoffrey E. Hinton. \textit{ImageNet Classification with Deep Convolutional Neural Networks}. Advances in Neural Information Processing Systems 25, 1097--1105, 2012.

\bibitem{resnet2016}
Kaiming He, Xiangyu Zhang, Shaoqing Ren, và Jian Sun. \textit{Deep residual learning for image recognition}. Proceedings of the IEEE Conference on Computer Vision and Pattern Recognition (CVPR), trang 770--778, 2016.

\bibitem{lstm1997}
Sepp Hochreiter và Jürgen Schmidhuber. \textit{Long short-term memory}. Neural Computation, 9(8), 1735--1780, 1997.

\bibitem{silver2016}
David Silver và cộng sự. \textit{Mastering the game of Go with deep neural networks and tree search}. Nature, 529, 484--489, 2016.

\bibitem{vaswani2017}
Ashish Vaswani và cộng sự. \textit{Attention Is All You Need}. Advances in Neural Information Processing Systems 30, 2017.

\bibitem{chollet2017deep}
François Chollet. \textit{Deep Learning with Python}. Manning Publications, 2017.

\bibitem{numpy_lstsq}
NumPy Developers. \textit{numpy.linalg.lstsq Documentation}. \url{https://numpy.org/doc/stable/reference/generated/numpy.linalg.lstsq.html}

\bibitem{sklearn_pitfalls}
Scikit-learn Developers. \textit{Common pitfalls and recommended practices: Data leakage}. \url{https://scikit-learn.org/stable/common_pitfalls.html}

\bibitem{sklearn_metrics}
Scikit-learn Developers. \textit{Metrics and scoring: Quantifying the quality of predictions}. \url{https://scikit-learn.org/stable/modules/model_evaluation.html}

\bibitem{wooldridge1995}
Michael Wooldridge và Nicholas R. Jennings. \textit{Intelligent Agents: Theory and Practice}. The Knowledge Engineering Review, 10(2), 115--152, 1995.

\bibitem{shoham2009}
Yoav Shoham và Kevin Leyton-Brown. \textit{Multiagent Systems: Algorithmic, Game-Theoretic, and Logical Foundations}. Cambridge University Press, 2009. \url{https://www.masfoundations.org/download.html}

\bibitem{rao1995}
Anand S. Rao và Michael P. Georgeff. \textit{BDI Agents: From Theory to Practice}. Proceedings of the First International Conference on Multiagent Systems (ICMAS), 312--319, 1995.

\bibitem{fipa_contractnet}
Foundation for Intelligent Physical Agents. \textit{FIPA Contract Net Interaction Protocol Specification}, SC00029H, Standard, 2002.

\bibitem{lowe2017}
Ryan Lowe, Yi Wu, Aviv Tamar, Jean Harb, Pieter Abbeel và Igor Mordatch. \textit{Multi-Agent Actor-Critic for Mixed Cooperative-Competitive Environments}. Advances in Neural Information Processing Systems 30, 2017.

\bibitem{yao2023}
Shunyu Yao và cộng sự. \textit{ReAct: Synergizing Reasoning and Acting in Language Models}. International Conference on Learning Representations (ICLR), 2023.

\bibitem{wu2024}
Qingyun Wu và cộng sự. \textit{AutoGen: Enabling Next-Gen LLM Applications via Multi-Agent Conversation}. Conference on Language Modeling (COLM), 2024.

\bibitem{cemri2025}
Mert Cemri và cộng sự. \textit{Why Do Multi-Agent LLM Systems Fail?}. arXiv:2503.13657, 2025.

\bibitem{fastapi_docs}
Sebastián Ramírez. \textit{FastAPI Documentation}. \url{https://fastapi.tiangolo.com/}

\bibitem{docker_docs}
Docker Inc. \textit{Docker Documentation: Containerizing Applications}. \url{https://docs.docker.com/}

\bibitem{render_docs}
Render Team. \textit{Render Documentation: Web Services Deployment}. \url{https://render.com/docs/web-services}

\bibitem{kaggle_datasets}
Kaggle Community. \textit{Public Datasets: Diabetes, Vietnam Housing Prices, Ecommerce Reviews}. \url{https://www.kaggle.com/}

\end{thebibliography}

\end{document}
"""

chapters = [
    ("00_intro.tex", "report/chapters/00_intro.tex"),
    ("01_history.tex", "report/chapters/01_history.tex"),
    ("02_ml.tex", "report/chapters/02_ml.tex"),
    ("03_cnn.tex", "report/chapters/03_cnn.tex"),
    ("04_rnn.tex", "report/chapters/04_rnn.tex"),
    ("05_deployment.tex", "report/chapters/05_deployment.tex"),
    ("06_multiagent.tex", "report/chapters/06_multiagent.tex"),
]

output_content = [header_part]

for name, path in chapters:
    with open(path, "r", encoding="utf-8") as f:
        content = f.read().strip()
    output_content.append(f"% --- BẮT ĐẦU chapters/{name} ---")
    output_content.append(content)
    output_content.append(f"% --- KẾT THÚC chapters/{name} ---\n")

output_content.append(footer_part)

final_text = "\n".join(output_content)

# Tự động loại bỏ dấu tiếng Việt trong các khối mã code \begin{lstlisting} ... \end{lstlisting}
s1 = u'ÀÁÂÃÈÉÊÌÍÒÓÔÕÙÚÝàáâãèéêìíòóôõùúýĂăĐđĨĩŨũƠơƯưẠạẢảẤấẦầẨẩẪẫẬậẮắẰằẲẳẴẵẶặẸẹẺẻẼẽẾếỀềỂểỄễỆệỈỉỊịỌọỎỏỐốỒồỔổỖỗỘộỚớỜờỞởỠỡỢợỤụỦủỨứỪừỬửỮữỰựỲỳỴỵỶỷỸỹ'
s0 = u'AAAAEEEIIOOOOUUYaaaaeeeiioooouuyAaDdIiUuOoUuAaAaAaAaAaAaAaAaAaAaAaAaEeEeEeEeEeEeEeEeIiIiOoOoOoOoOoOoOoOoOoOoOoOoUuUuUuUuUuUuUuYyYyYyYy'
trans = str.maketrans(s1, s0)

pattern_lst = re.compile(r'(\\begin\{lstlisting\}(?:\[.*?\])?\n)(.*?)(\\end\{lstlisting\})', re.DOTALL)
def clean_lst(match):
    opening = match.group(1)
    code = match.group(2)
    closing = match.group(3)
    clean_code = code.translate(trans)
    return opening + clean_code + closing

final_text = pattern_lst.sub(clean_lst, final_text)

with open("report/main.tex", "w", encoding="utf-8") as f:
    f.write(final_text)

print("Đã lắp ráp thành công report/main.tex với đầy đủ định dạng đóng quyển và các chương!")
