#  You are given a string. Split the string on a " " (space) delimiter and join using a - hyphen. 


def split_and_join(line):
    # writing my code here
     return "-".join(line.split(" "))

   
if __name__ == '__main__':
    line = input()
    result = split_and_join(line)
    print(result)