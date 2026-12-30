class Solution(object):
    def isValid(self, s):
        st = []
        for i in s:
            if len(st) == 0:
                st.append(i)
            else:
                if st[-1] == '(' and i == ')':
                    st.pop()
                elif st[-1] == '{' and i == '}':
                    st.pop()
                elif st[-1] == '[' and i == ']':
                    st.pop()
                else:
                    st.append(i)
        
        if not st:
            return True
        return False