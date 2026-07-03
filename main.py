from elements  import Rocket
import utlis
import config
import sys



def main():
    try:
        r1=Rocket("falcon 9","mars"," Liquid Oxygen ","Nei_Armstrong" ,"Hubble")
    except ValueError:
        sys.exit ("Invalid component type")
    comp=[r1]
    utlis.list_element(comp)

if __name__ == "__main__":
    main()
