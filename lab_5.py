from enum import Enum

class GovernmentType(Enum):
    DEMOCRACY = 1
    REPUBLIC = 2
    AUTOCRACY = 3
    MONARCHY = 4

class Country:
    def __init__(self, name, capital, code, population, area, gdp, government):
        
        self._name = name
        self._capital = capital
        self._code = code
        self._government = government
        
    
        self._population = 0
        self._area = 1.0  
        self._gdp = 0.0

        
        self.set_population(population)
        self.set_area(area)
        self.set_gdp(gdp)
        
    def __del__(self): pass


    def get_name(self):
        return self._name

    def get_code(self):
        return self._code

    def get_population(self):
        return self._population

    def get_area(self):
        return self._area

    def get_gdp(self):
        return self._gdp

    def get_government(self):
        return self._government
    

    def set_population(self, value):
        try:
            val = int(value)
            if val < 0:
                print(f"Помилка для {self._name}: Населення ({val}) не може бути від’ємним.")
            else:
                self._population = val
        except ValueError:
             print(f"Помилка для {self._name}: Некоректний формат населення.")


    def set_area(self, value):
        try:
            val = float(value)
            if val <= 0:
                print(f"Помилка для {self._name}: Площа ({val}) не може бути від'ємною або нулем.")
            else:
                self._area = val
        except ValueError:
            print(f"Помилка для {self._name}: Некоректний формат площі.")
    
    def set_gdp(self, value):
        try:
            val = float(value)
            if val < 0:
                print(f"Помилка для {self._name}: ВВП ({val}) не може бути від’ємним.")
            else:
                self._gdp = val
        except ValueError:
            print(f"Помилка для {self._name}: Некоректний формат ВВП.")


    def density(self):       
        return self._population / self._area

    def print_info(self):
        print(f"{self._name} ({self._code}) | столиця: {self._capital} | "
              f"правління: {self._government.name} | популяція: {self._population:,} | "
              f"площа: {self._area:,.0f} км² | ВВП: {self._gdp:,.1f} млрд | "
              f"густина: {self.density():.2f}/км²")


class Land:
    def __init__(self, name):
        self._name = name
        self._countries = []
    def __del__(self): pass

    def add_country(self, c: Country):
        if any(x.get_code() == c.get_code() for x in self._countries):
            return
        self._countries.append(c)

    def get_countries(self):
        return list(self._countries)

    # сортування
    def sort_by_gdp(self, desc=True):
        self._countries.sort(key=lambda c: c.get_gdp(), reverse=desc)

    def sort_alphabet(self, desc=False):
        self._countries.sort(key=lambda c: c.get_name().lower(), reverse=desc)
         

    def sort_by_density(self, desc=True):
        self._countries.sort(key=lambda c: c.density(), reverse=desc) # сортування за густиною


    # вибір країни за параметрами 
    def choose(self, min_gdp=None, max_density=None, gov_types=None):
        result = []
        for c in self._countries:
            if c.get_area() == 1.0 and c.get_population() > 0:
                pass 
            if min_gdp is not None and c.get_gdp() < min_gdp:
                continue
            if max_density is not None and c.density() > max_density:
                continue
            if gov_types is not None and c.get_government() not in gov_types:
                continue
            result.append(c)
        return result

# функція густини
def calculate_population_density(countries):
    
    if not countries:
        return 0.0
    return sum(c.density() for c in countries) / len(countries)


def main():

    ua = Country("Ukraine", "Kyiv", "UA", -8, 603_700, 160.0, GovernmentType.REPUBLIC)
    pl = Country("Poland", "Warsaw", "PL", 38_000_000, 312_696, 700.0, GovernmentType.REPUBLIC)
    de = Country("Germany", "Berlin", "DE", 83_000_000, 357_386, 4300.0, GovernmentType.REPUBLIC)
    fr = Country("France", "Paris", "FR", 66_000_000, 551_695, 3050.0, GovernmentType.REPUBLIC)
    gb = Country("United Kingdom", "London", "GB", 67_000_000, 242_495, 3340.0, GovernmentType.MONARCHY)
    us = Country("United States", "Washington", "US", 333_000_000, 9_833_520, 27_000.0, GovernmentType.DEMOCRACY)
    ca = Country("Canada", "Ottawa", "CA", 39_000_000, 9_984_670, 2240.0, GovernmentType.DEMOCRACY)
    br = Country("Brazil", "Brasilia", "BR", 216_000_000, 8_515_767, 2080.0, GovernmentType.REPUBLIC)
    cn = Country("China", "Beijing", "CN", 1_425_000_000, 9_596_961, 19_374.0, GovernmentType.REPUBLIC)
    jp = Country("Japan", "Tokyo", "JP", 125_000_000, 377_975, 4410.0, GovernmentType.MONARCHY)

    land = Land("The Earth")
    for c in (ua, pl, de, fr, gb, us, ca, br, cn, jp):
        land.add_country(c)

    print("=== Усі країни:")
    for c in land.get_countries():
        c.print_info()

    print("\n---")
    
    print("=== Сортування за абеткою:")
    land.sort_alphabet()
    for c in land.get_countries():
        print(c.get_name())
        
    print("\n---")

    print("=== Сортування за ВВП:")
    land.sort_by_gdp()
    for c in land.get_countries():
        print(f"{c.get_name()} — {c.get_gdp():,.1f} млрд")

    print("\n---")
    
    print("=== Середня густина (UA, PL, DE):")
    avg = calculate_population_density([ua, pl, de])
    print(f"avg = {avg:.2f} ос/км²")

    print("\n---")

    print("=== Вибір країн (min_gdp=600, max_density=500, gov=дем/респ):")
    chosen = land.choose(
        min_gdp=600,
        max_density=500,
        gov_types=[GovernmentType.DEMOCRACY, GovernmentType.REPUBLIC]
    )
    for c in chosen:
        print(c.get_name())

    print("\n---")

    print("=== Країни з типом правління Монархія:")
    monarchies = land.choose(gov_types=[GovernmentType.MONARCHY])
    for c in monarchies:
        print(f"{c.get_name()} — густина населення: {c.density():.2f} осіб/км²")
    

if __name__ == "__main__":
    main()