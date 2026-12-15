import os
import random
import sys
import json
import shutil

# getting the name of the directory
# where the this file is present.
current = os.path.dirname(os.path.realpath(__file__))
 
# Getting the parent directory name
# where the current directory is present.
parent = os.path.dirname(current)
parentmore = os.path.dirname(parent)
 
# adding the parent directory to 
# the sys.path.
sys.path.append(parentmore)

from classes.sentence import Sentence
from classes.xmllib import XmlLib

class User:
    def get():
        u = {}
        u["name"] = Sentence.getName()
        u["id"] = random.randint(10000, 99999)

        xmlstr = XmlLib.object_to_xmlstr(u, "user")
        XmlLib.writefile(XmlLib.baseuserspath + str(u["id"]) + ".xml", xmlstr)     

        return u