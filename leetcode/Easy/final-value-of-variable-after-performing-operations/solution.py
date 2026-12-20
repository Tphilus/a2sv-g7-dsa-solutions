
    def finalValueAfterOperations(self, operations: list[str]) -> int:
        operators = {
            "++X" : 1,
            "X++" : 1,
            "--X" : -1,
            "X--" : -1
        }
        res = 0

        for i in operations:
            res += operators.get(i, 0)
    
        return res
