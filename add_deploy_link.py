import re

with open('report/main.tex', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Add to Intro
intro_target = r"(\\textbf\{Mã nguồn dự án \(Source Code\):\}.*?\\url\{https://github.com/HandQ2212/intel-sys-assignment-07\})"
intro_replacement = r"\1\n\n\\textbf{Trang web Demo (Live Demo):} Dự án đã được triển khai thực tế trên nền tảng Cloud. Bạn có thể trải nghiệm trực tiếp tại đường dẫn: \\url{https://intel-sys-assignment-07.onrender.com/}"
content = re.sub(intro_target, intro_replacement, content, count=1)

# 2. Add to Deployment chapter (after \subsection{Tổng quan Kiến trúc Triển khai})
deploy_target = r"(Kiến trúc phân tách này không chỉ giúp cho việc bảo trì mã nguồn dễ dàng hơn mà còn cho phép khả năng mở rộng linh hoạt\..*?CDN nhẹ\.)"
deploy_replacement = r"\1\n\n\\textbf{Lưu ý quan trọng:} Toàn bộ hệ thống Backend và Frontend của dự án này đã được triển khai (deploy) hoàn chỉnh lên nền tảng đám mây Render. Người dùng có thể truy cập và trải nghiệm trực tiếp tại đường dẫn: \\url{https://intel-sys-assignment-07.onrender.com/}."
content = re.sub(deploy_target, deploy_replacement, content, count=1)

with open('report/main.tex', 'w', encoding='utf-8') as f:
    f.write(content)
