
                    list_val[left], list_val[right] = list_val[right], list_val
                    [left]
                    left += 1
                    right -= 1
        
                return "".join(list_val)
        
        return word
                