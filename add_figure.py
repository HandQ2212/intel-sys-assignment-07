with open('report/main.tex', 'r', encoding='utf-8') as f:
    content = f.read()

deploy_target = "\\subsection{Xây dựng Backend với FastAPI}"
deploy_replacement = """\\begin{figure}[H]
    \\centering
    \\IfFileExists{figures/web_demo.png}{%
        \\includegraphics[width=0.9\\textwidth]{figures/web_demo.png}
    }{%
        \\fbox{\\rule{0pt}{3in} \\rule{0.9\\textwidth}{0pt}} % Placeholder
    }
    \\caption{Giao diện chính của hệ thống triển khai thực tế trên Web}
    \\label{fig:web_demo}
\\end{figure}

\\subsection{Xây dựng Backend với FastAPI}"""

content = content.replace(deploy_target, deploy_replacement)

with open('report/main.tex', 'w', encoding='utf-8') as f:
    f.write(content)
