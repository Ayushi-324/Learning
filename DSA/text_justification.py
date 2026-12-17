class Solution:
    def fullJustify(self, words: list[str], maxWidth: int) -> list[str]:
        res = []
        line = []  # current line ke words
        num_of_letters = 0  # current line ke total characters (bina spaces ke)

        for w in words:
            # Check karo agar naya word + minimum spaces (len(line)) maxWidth cross karta hai
            if num_of_letters + len(w) + len(line) > maxWidth:
                # Extra spaces ko evenly distribute karo (round-robin style)
                for i in range(maxWidth - num_of_letters):
                    # Agar 1 hi word hai to index 0 pe space add hoga, warna gaps mein
                    line[i % (len(line) - 1 or 1)] += ' '
                
                res.append(''.join(line))
                line, num_of_letters = [], 0  # next line ke liye reset

            line.append(w)
            num_of_letters += len(w)

        # Last line left-justified honi chahiye, aur end mein bache hue spaces
        last_line = ' '.join(line)
        res.append(last_line + ' ' * (maxWidth - len(last_line)))

        return res

GREEDY APPROACH     tc- O(n*maxwidth) hr word process once & str join line width ke proportional        sc- O(maxwidth) to store curr line 
