text = "X-DSPAM-Confidence:    0.8475"
pos=text.find(':')
piece=text[pos+1:]
stipped=piece.strip()
flt=float(piece)
print(flt)