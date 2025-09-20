"""
class object_helper
"""

import numpy as np
import json

class NumpyArrayEncoder(json.JSONEncoder):
  def default(self, obj):
    if isinstance(obj, np.ndarray):
      return obj.tolist()
    return json.JSONEncoder.default(self, obj)

class NumpyArrayDecoder(json.JSONDecoder):
  def default(self, data_list_str):
    if len(data_list_str) > 0:
      return np.array(data_list_str)
    return np.array()

class object_helper:
  """
  Allows objects of this class to be serialized and deserialized.
  """
  def __init__(self, np1=[], np2=[]):
    self.np1 = np1
    self.np2 = np2
    print("class_serializer:init")

  def __str__(self):
    return self.as_size_str()
  
  def as_size_str(self):
    return f"np1.size: {self.np1.size}, np2.size: {self.np2.size}"
  
  def as_complete_str(self):
    return json.dumps(self.np1.tolist()) + ", " + json.dumps(self.np2.tolist())
  
  def toJSON(self):
    dict = {
      "np1" : self.np1.tolist(),
      "np2" : self.np2.tolist()
      #  "np1" : json.dumps(self.np1, cls=NumpyArrayEncoder),
      #  "np2" : json.dumps(self.np2, cls=NumpyArrayEncoder)
      }
    dict["cksum"] = 999 #len(dict["np1"]) + len(dict["np2"])
    encoded = json.dumps(dict)
    return encoded
  
  def fromJSON(self, data=""):
    if data == "":
      print("fromJSON: no data")
      return
    dict = json.loads(data) # JSON object to dictionary[key]=value
    # dict = json.loads(data, cls=NumpyArrayDecoder)
    print(f">> dict: {dict.__str__()}")
    self.np1 = np.array(dict["np1"], dtype=np.uint32)
    self.np2 = np.array(dict["np2"])
    cksum = dict["cksum"]
    print(f"fromJSON:\n{dict}")
    print(dict['np1'], len(dict['np1']))
    print(dict['np2'], len(dict['np2']))
    print(f"cksum: {cksum}")
    # if cksum != (len(np1) + len(np2)):
    #   print("warning: invalid data checksum")

  def serialize(self, filename=""):
    """
    Save self to file
    """
    print(f"serializing object to file {filename}\n")
    if len(filename) <= 0:
      print(f"Cannot serialize object with missing filename.")
      return
    with open(filename, "w") as file:
      file.write(self.toJSON())
      file.flush()
      file.close()

  def deserialize(self, filename=""):
    """
    Load object from file
    """
    if len(filename) <= 0:
      print(f"Cannot deserialize object with missing filename.")
      return
    data = ""
    with open(filename, "r+") as file:
      file.seek(0)
      data = file.readline()
      file.close()
    self.fromJSON(data)