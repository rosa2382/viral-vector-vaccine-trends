from Bio import Entrez
Entrez.email = "virologysaji23@gmail.com"
q = '("adenovirus vector"[Title/Abstract]) AND vaccine[Title/Abstract] AND 2020[dp]'
r = Entrez.read(Entrez.esearch(db="pubmed", term=q, retmax=0))
print(r["Count"])