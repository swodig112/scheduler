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
        

optional_courses = [
    Course("LABI",  [21], 1),
    Course("LABI",  [24], 1),
    Course("LABI",  [42], 1),
    Course("Machine Workshop", [3], 1),
    Course("Machine Workshop", [4], 1),
    Course("Electrotechnique", [2], 1),
    Course("Electrotechnique", [14], 1),
    Course("Numerical Computations", [2, 23], 3),
    Course("Programming", [2, 12], 3),
    Course("Mathematical Physics II", [3, 43], 3),
    Course("Programming", [11, 23], 3),
    Course("Cosmology", [2, 11], 3),
    Course("Gravity", [3, 11], 3),
    Course("QFT-1", [1, 13]),
    Course("Optics Lab", [13, 14], 2),
    Course("Optics Lab", [11, 12], 2)
]

mandatory_courses = [
    Course("Quantum Mechanics II", [2, 21], 3),
    Course("Astronomy", [12, 23], 3)
]

optional_courses += [
    Course("Ensan dar Eslam", [4], 2, "۹۰۱۲۰۰۹_۱۲ محمدعلی پودینه"),
    Course("Ensan dar Eslam", [23], 2, "۹۰۱۲۰۰۹_۱۳ رنجبر حاج لو حسين"),
    Course("Enghelab Eslami", [13], 2, "۹۰۱۲۰۱۰_۲۳ صفري محمد")
]
