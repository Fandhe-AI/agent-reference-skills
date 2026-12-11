"""codeblocks.py の LI / CODEISH を codescan.py と共有する（codeblocks.py から写した。変更時は両方を直す）。"""
import re
LI = re.compile(r"^(\s*)([-*+]|\d+[.)])\s+")
CODEISH = re.compile(r"^\s*(gcloud|kubectl|terraform|export |cd |git |curl|bq |gsutil|helm|docker|npm|npx|pip|python|java |go |sudo|mkdir|cat |echo|SELECT|WITH|INSERT|CREATE|UPDATE|DELETE|ALTER|GRANT|#|\{|\}|module |resource |variable |provider |data \"|output |locals|[A-Za-z_][A-Za-z0-9_.]*\s*[:=]|\$|<|\[|//|import |from |def |\"|-- |Set-|New-|Get-|Add-|Install-|Import-|Invoke-|\.\\|C:\\|dsquery|netdom|ldifde|nltest|repadmin|setspn|\w+\.(sh|py|ps1|exe)\b)")
