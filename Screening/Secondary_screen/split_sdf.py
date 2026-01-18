import sys, os
from multiprocessing import Pool

def save_conf(conformer, prefix):

    name = conformer.split("\n")[0]
    conformer = conformer + "$$$$\n"

    with open(prefix + "/" + name + ".sdf", "w") as fwr:
        fwr.write(conformer)
        fwr.close()


if __name__ == "__main__":

    os.system("rm -rf " + sys.argv[1].split(".")[0])

    with open(sys.argv[1], "r") as f:
        f = f.read().split("$$$$\n")

        os.system("mkdir -p " + sys.argv[1].split(".")[0])

        files = ((mol, sys.argv[1].split(".")[0]) for mol in f if mol != "")

        with Pool(32) as pool:
            pool.starmap(save_conf, files)
