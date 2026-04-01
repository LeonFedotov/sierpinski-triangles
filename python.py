def drawSerp(dept=32, drawChar='*', lastLine=[]):
	if not dept: return
	newLine = [1 if x in (0,len(lastLine)) else lastLine[x-1]+lastLine[x] for x in range(len(lastLine)+1)]
	gap = ' '*len(drawChar)
	print(gap*(dept-1) + gap.join(drawChar if v%2 else gap for v in newLine))
	drawSerp(dept-1, drawChar, newLine)
