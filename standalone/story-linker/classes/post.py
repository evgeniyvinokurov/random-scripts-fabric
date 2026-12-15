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

from classes.xmllib import XmlLib
from classes.sentence import Sentence
from classes.char import Char


class Post:
    id = 0
    text = ""
    time = 0
    patterns = []
    p = {}

    def __init__(self, s: Sentence, id):
        self.patterns = []
        if s != None:
            self.id = random.randint(10000, 99999)
            self.text = s.text
            self.time = 0
            self.patterns = s.patterns
            self.jsons = json.dumps(s.obj)
            self.save()
        elif id != None:
            self.id = id
            p = self.get(id)
            if p != None:
                self.text = p["text"]
                self.time = p["time"]
                self.jsons = p["jsons"]
                for k in list(p.keys()):
                    if "pattern" in k:
                        self.patterns.append(p[k])
        
    def save(self):
        post = {}
        post["id"] = self.id
        post["text"] = self.text
        post["time"] = self.time
        post["jsons"] = self.jsons

        j = 0
        for i in self.patterns:
            post["pattern"+str(j)] = i
            j = j + 1

        xmlstr = XmlLib.object_to_xmlstr(post, "post")
        XmlLib.writefile(XmlLib.basepath + str(post["id"]) + ".xml", xmlstr)        
    
    def update(self, id, time):
        post = self.get(id)
        post["time"] = time
        post.save()
    
    def get(self, id):
        for file in os.listdir(XmlLib.basepath):
            if ".xml" in file:            
                xmlfile = XmlLib.xmlfile(XmlLib.basepath + file)            
                p = XmlLib.xml_to_dict(xmlfile, "post")
                if str(p["id"]) == str(id):
                    return p 
        return None   
    
    def done(self):        
        shutil.move(XmlLib.basepath + self.id + ".xml", XmlLib.basepathdone + self.id + ".xml")

    @staticmethod
    def all():
        file = XmlLib.basepath + "1.xml"
        os.makedirs(os.path.dirname(file), exist_ok=True)

        posts = []
        for file in os.listdir(XmlLib.basepath):
            if ".xml" in file:            
                xmlfile = XmlLib.xmlfile(XmlLib.basepath + file)            
                p = XmlLib.xml_to_dict(xmlfile, "post")
                posts.append(p)
        return posts   
    
    @staticmethod
    def counted():
        file2 = XmlLib.basepathdone + "1.xml"
        os.makedirs(os.path.dirname(file2), exist_ok=True)

        posts = []
        for file in os.listdir(XmlLib.basepathdone):
            if ".xml" in file:            
                xmlfile = XmlLib.xmlfile(XmlLib.basepathdone + file)            
                p = XmlLib.xml_to_dict(xmlfile, "post")
                jsoned = json.loads(p["jsons"])
                posts.append({"id": p["id"], "1st": jsoned["1st"]})
        return posts   
             
    @staticmethod
    def check():   
        posts = Char.all()     
        return posts  
    
