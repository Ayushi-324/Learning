class Solution:
    def restoreIpAddresses(self, s: str) -> list[str]:
        res = []
        # 4 se kam ya 12 se zyada length invalid hai
        if len(s) < 4 or len(s) > 12:
            return res

        def backtrack(start, dots, ip):
            # 4 parts ban gaye aur string khatam -> valid IP
            if dots == 4 and start == len(s):
                res.append(ip[:-1]) # Extra dot hatao
                return
            if dots == 4:
                return

            # 1 se 3 digits tak ke tukde try karo
            for length in range(1, 4):
                if start + length > len(s):
                    break
                
                part = s[start : start + length]
                
                # Leading zero ("01") ya > 255 skip karo
                if (len(part) > 1 and part[0] == '0') or int(part) > 255:
                    continue
                
                backtrack(start + length, dots + 1, ip + part + ".")

        backtrack(0, 0, "")
        return res


Backtracking -----har step par 1, 2, ya 3 digits ka valid part choose....
tc- O(1) max 3^4 = 81 combinations        sc- O(1) recursion depth max 4 
