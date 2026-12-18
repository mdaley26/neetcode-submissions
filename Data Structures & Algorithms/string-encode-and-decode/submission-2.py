class Solution:

    def encode(self, strs: List[str]) -> str:
        ret = ""
        for s in strs:
            ret += str(len(s)) + "#" + s
        return ret

    def decode(self, s: str) -> List[str]:
        resList, curInd = [], 0
        while curInd < len(s):
            delimiter = s.find("#", curInd)
            length = int(s[curInd:delimiter])
            resList.append(s[delimiter + 1:delimiter + 1 + length])
            curInd = delimiter + 1 + length
        return resList
