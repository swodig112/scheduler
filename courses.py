from colorama import Fore, Back, Style

class Course:
    def __init__(self, name, times, vahed = 3, code = ''):
        self.name = name
        self.times = times
        self.vahed = vahed
        self.code = code

    def conflicts(self, other):
        for i in self.times:
            if i in other.times:
                return True
        return False

    def __str__(self):
        if self.vahed == 1:
            res = Fore.YELLOW
        elif self.vahed == 2:
            res = Fore.GREEN
        elif self.vahed == 3:
            res = Fore.BLUE
        res += self.name + ' ' + self.code + Style.RESET_ALL
        return res

    def __add__(self, v):
        if type(v) == type(self):
            return Course('', [], v.vahed + self.vahed)
        # return v + self.vahed

class Schedule:
    def __init__(self, courses = []):
        self.courses = courses.copy()
        self.vaheds = 0
        for i in self.courses:
            self.vaheds += i.vahed
        
mandatory_courses = [Course("Calculus I", [1, 21]),
                     Course("Programming", [2, 22])]
optional_courses = [Course("Literature", [1, 23]),
                    Course("Philosophy", [3, 23])]
