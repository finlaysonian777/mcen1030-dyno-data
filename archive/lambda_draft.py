## AFR to Torque (add bool func for Rich or lean afr) + Find torque peak

lam = 0
def lamVal (lam):
    if lam > 1:
      return ("lean")
    elif lam < 1:
      return ("rich")
    else:
      return ("Stoichiametric")
def


