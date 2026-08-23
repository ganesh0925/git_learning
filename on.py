# def solve(s, m):
#     n = len(s)
#     if n % 2:
#         return -1
    
#     # Check if already balanced
#     balance = 0
#     for c in s:
#         balance += 1 if c == '[' else -1
#         if balance < 0:
#             break
#     if balance == 0:
#         return 0
    
#     # Check if permanent brackets are valid (never go negative when reading permanent only)
#     perm_balance = 0
#     for i in range(n):
#         if m[i] == 'P':
#             perm_balance += 1 if s[i] == '[' else -1
#             if perm_balance < 0:
#                 return -1
    
#     if perm_balance != 0:
#         return -1
    
#     # Count brackets in pencil positions
#     pencil_brackets = [s[i] for i in range(n) if m[i] == 'p']
#     pencil_open = sum(1 for c in pencil_brackets if c == '[')
#     pencil_close = sum(1 for c in pencil_brackets if c == ']')
    
#     # If open and close counts match in pencil positions, use swaps
#     if pencil_open == pencil_close:
#         # Count how many swaps needed
#         target = ['['] * pencil_open + [']'] * pencil_close
#         swaps = sum(1 for i in range(len(pencil_brackets)) 
#                    if pencil_brackets[i] != target[i] and pencil_brackets[i] == ']')
#         return swaps
    
#     # Need rewrites to balance counts
#     else:
#         rewrites = abs(pencil_open - pencil_close) // 2
#         return rewrites * 2

# s = input()
# m = input()
# print(solve(s, m))


s=input()
m=input()
n=len(s)

if n%2:print(-1)
else:
 pb=0
 for i in range(n):
  if m[i]=='P':pb+=1 if s[i]=='[' else -1
  if pb<0:print(-1);exit()
 if pb:print(-1);exit()
 
 p=[s[i] for i in range(n) if m[i]=='p']
 if not p:print(0);exit()
 
 po=p.count('[')
 pc=len(p)-po
 
 if po==pc:
  t=['['] * po + [']'] * pc
  ans=sum(1 for i in range(len(p)) if p[i]!=t[i] and p[i]==']')
  print(ans)
 else:
  print(abs(po-pc))