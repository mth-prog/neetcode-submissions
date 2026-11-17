class Solution:

    

    def encode(self, strs: List[str]) -> str:
        teste=""
        for i in range(len(strs)):
            teste = teste + 'pinto' + strs[i]
        
        return teste


    def decode(self, s: str) -> List[str]:
        if len(s) == 0:
            return []

        for i in s:
            teste = s.split('pinto')
            teste.remove('')

        return teste 

