#!/bin/env python

from io import RawIOBase

class Files(RawIOBase):

  def __init__(self):
    file_name = file
    try:
      self.file = open(file_name, 'wt')
    except Exception as file_error:
      print('Open json file ' + file_name + ' failed!')
      print(file_error.args)
      sys.exit(1)
  
  def file_read(self):
    try:
      self.file.read()
    except Exception as file_error:
      print('Read file ' + ' failed!')
      print(file_error.args)
  
  def file_close(self, file):
    try:
      self.file.close()
    except Exception as file_error:
      print('Close file ' + ' failed!')
      print(file_error.args)

class Output(Files):

  def __init__(self, file, suffix):
    file_name = file + '.' + suffix
    try:
      self.file = open(file_name, 'wt')
    except Exception as file_error:
      print('Open json file ' + file_name + ' failed!')
      print(file_error.args)
      sys.exit(1)
  
  def output_line(self, content):
    try:
      self.file.write(content)
    except Exception as file_error:
      print('Write file ' + content + ' failed!')
      print(file_error.args)

class Input(Files):

  import json

  json_file = []

  def __init__(self, file_name):
    try:
      self.file = open(file_name, 'rt')
      self.file_name = file_name
      Input.json_file.append(file_name)
      self.content = self.json.load(self.file)
      print('Input_file ', Input.json_file, type(self.file), self.file)
    except Exception as file_error:
      print('Open json file ' + file_name + ' failed!')
      print(file_error.args)
      sys.exit(1)

  def get_content(self):
    content = self.content
    return content

  def json_open(self):
    try:
      file_open = open(self, 'rt')
      print('Input content ', content)
    except Exception as file_error:
      print('Open json file ' + file_name + ' failed!')
      print(file_error.args)
      sys.exit(1)
    return file_open

  def json_read(self):

    import json

    try:
      content = self.file.read()
      #content = json.dumps(content_raw)
    except Exception as file_error:
      print('json read ' + ' failed!')
      print(file_error.args)
      sys.exit(1)
    return content

  def json_load(self):
    from json import load
    try:
      print('self id ', id(self), self)
      content = self.json.load(self)
    except Exception as file_error:
      print('json load ' + str(id(self)) + ' failed!')
      print(file_error.args)
      sys.exit(1)
    return content

import argparse
import json
import sys

parameters = len(sys.argv)-1
if parameters == 0:
  print('No parameters, exiting...')
  sys.exit(1)
else:
  file_name = sys.argv[1]

print('file_name ', file_name)
file_object = Input(file_name)
#json_file = file_object.json_open()

content = file_object.get_content()
print('content ', content)

