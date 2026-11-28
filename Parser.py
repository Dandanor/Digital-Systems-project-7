class Parser:
    def __init__(self,file_path):
        self.file = open(file_path, "r")
        self.current_command = None
        self.next_line = None
        self._read_next()
    
    def _read_next(self): #read and update next_line
        self.next_line = None
        for line in self.file:
            line = line.split("//")[0].strip()
            if line: #if line exists
                self.next_line = line
                return
    
    def hasMoreLines(self):
        if self.next_line:
            return True
        return False
    
    def advance(self):
        self.current_command = self.next_line
        self._read_next()
    
    def commandType(self):
        first = self.current_command.split()[0] #first word if enough to determine type
        match first:
            case "push":
                return "C_PUSH"
            case "pop":
                return "C_POP"
            case "add" | "sub" | "neg" | "eq" | "gt" | "lt" | "and" | "or" | "not":
                return "C_ARITHMETIC"
            case "label":
                return "C_LABEL"
            case "goto":
                return "C_GOTO"
            case "if-goto":
                return "C_IF"
            case "function":
                return "C_FUNCTION"
            case "call":
                return "C_CALL"
            case "return":
                return "C_RETURN"
    
    def arg1(self):
        parts = self.current_command.split()
        if self.commandType() == "C_ARITHMETIC":
            return parts[0]
        return parts[1]
    
    def arg2(self):
        parts = self.current_command.split()
        return int(parts[2])

    def close(self):
        self.file.close()
