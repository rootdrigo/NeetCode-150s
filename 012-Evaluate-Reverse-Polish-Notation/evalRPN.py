class Solution:
  operations = {
    "+": lambda a, b : a + b,
    "-": lambda a, b : a - b,
    "*": lambda a, b : a * b,
    "/": lambda a, b : int(a/b)
  }

def evalRPN(self, tokens: List[str]) -> int:
  result = 0
  terms = []
  for token in tokens:
    if token in self.operations.keys():
      result = self.operations[token](terms[-2], terms[-1])
      terms.pop()
      terms[-1] = result
    else:
      terms.append(int(token))
  return terms[-1]
