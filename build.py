# Inlines questions.js and escapes non-ASCII so index.html stays one ASCII-only file
s=open('template.html',encoding='utf-8').read().replace('/*QUESTIONS*/',open('questions.js',encoding='utf-8').read())
s=''.join(c if ord(c)<128 else ('\\u%04X'%ord(c) if ord(c)<0x10000 else '\\u{%X}'%ord(c)) for c in s)
open('index.html','w').write(s)
