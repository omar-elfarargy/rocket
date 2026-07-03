class Rocket:
    def __init__(self,Rocket,planet, fuel,satellite,astronaut):
        self.Rocket=Rocket
        self.fuel=fuel
        self.planet=planet
        self.satellite=satellite
        self.astronaut=astronaut


    def __str__(self):
        return f"the rocket name is {self.Rocket} IT WILL GO TO {self.planet} by  {self.astronaut} to put {self.satellite}  with fuel{self.fuel}               "
        


        