#!/bin/env python3

import argparse
import classes_cj2 as j2
import json
import sys
from lxml import etree
from json2xml import json2xml
from json2xml.utils import readfromurl, readfromstring, readfromjson
from subprocess import Popen, PIPE
from xml.sax.saxutils import escape, quoteattr

j2_objects = {}
global j2_seed 
j2_seed = 0
j2_parent = 0

def main():

  '''
  '''

  content = init_main()
  print('after init main ', len(content), type(content))
  global j2_seed, j2_parent
  for element in content:
    el_type = get_json_type(element)
    if el_type == 'Object':
      object_keys = element.keys()
      parent_seed = j2_parent
      #print('main loop object_keys ', object_keys)
      for key in object_keys:
        object_value = element[key]
        #print('main Object', key, 'Json Object')
        next_seed = dig_container(parent_seed, key, object_value, json_log)
        #id_element = j2.Dict(j2_seed, j2_parent, key, element[key])
        #json_log.write('main Object ' + ' ' + str(j2_seed) + ' ' + str(j2_parent) + ' ' + str(key) + ' ' + str(id_element) + '\n')
        #dict_update(j2_objects, j2_seed, id_element)
        #globals()["j2_seed"] += 1
        #print('main Object', next_seed, j2_seed, 'After dig container')
        j2_seed += 1
      #print('main after dict_update ', j2_seed)
      #print('main j2_objects after dict_update ', j2_objects)
      #next_seed = dig_container(element, j2_seed, json_log)
      #j2_seed = next_seed
      #print('main after dig_container', j2_seed)
    elif el_type == 'Array':
      id_element = j2.List(j2_seed, content)
      #print(id_element, 'Json Array')
      json_log.write('main Array ' + ' ' + str(j2_seed) + str(key) + str(element) + '\n')
      #dict_update(j2_objects, j2_seed, j2_parent, element)
      j2_seed += 1
      next_seed = dig_container(element, j2_seed, json_log)
      j2_seed = next_seed
      #print(seed)
    else:
      json_log.write('main else: ' + ' ' + str(j2_seed) + str(key) + str(element) + '\n')
      print(type(element))
      print('Invalid JSON file!') 

    print('main after collect ', j2_seed)

  exit_main(json_log)
'''
End of navigaton
'''

def dig_container (parent_seed, key, container, json_log):

  seed = globals()["j2_seed"]
  if container is None:
    container = 'NoneType or None'
  id_container = j2.Dict(seed, parent_seed, key, container)
  dict_update(j2_objects, seed, id_container)
  #print(end_tags)
  json_log.write('dig container ' + ' ' + str(seed) + ' ' + str(parent_seed) + ' ' + str(key) + ' ' + str(id(container)) + '\n')
  parent_seed = seed
  seed += 1
  globals()["j2_seed"] += 1
  el_type = get_json_type(container)
  #print('dig container entry ', type(container), parent_seed)
  if el_type == 'Object':
    xml_set = (seed, key)
    end_tags.append(xml_set)
    xml_start_tag(key)
    object_keys = container.keys()
    #print('dig container object ', object_keys, container)
    for object_key in object_keys:
      id_container = dig_container(parent_seed, object_key, container[object_key], json_log) 
    xml_set = end_tags.pop()
    tag = xml_set[1]
    xml_end_tag(tag)
    globals()["j2_seed"] = j2_seed
  elif el_type == 'Array':
    #print('dig container list item found', container)
    for list_item in container:
      #xml_content('<' + str(key) + '>' + list_item + '</' + str(key) +'>\n')
      id_container = dig_container(parent_seed, key, list_item, json_log) 
    globals()["j2_seed"] = j2_seed
  else:
    #print('j2_objects seed', seed)
    #print('dig container else ', container)
    container2line = str(container).split('\n')
    tag = clean_tag(key)
    key_value = '<' + tag + '>'
    xml_content(key_value)
    for content_line in container2line:
      strip_gt = content_line.replace('&gt', '-')
      content_line = remove_non_printable(strip_gt)
      content_string  = content_line.replace('&gt', '-')
      clean_content =  quoteattr(content_string)[1:-1] + '<br/>\n'
      xml_content(clean_content)
    key_value = '</' + tag + '>\n'
    xml_content(key_value)
    json_log.write('dig container else: ' + ' ' + str(seed) + ' ' + str(parent_seed) + ' ' + str(key) + ' ' + str(container) + '\n') 
    seed = globals()["j2_seed"]
    seed += 1
    globals()["j2_seed"] = seed

  return(seed)

def remove_non_printable(content):
    return ''.join(c for c in content if c.isprintable())

def clean_tag(dirty_tag):

  if str(dirty_tag)[0].isdigit():
    dirty_tag = '_' + dirty_tag

  tag = dirty_tag.replace( '/', '_' )

  return str(tag)

def xml_content(content):

  #content2xml = escape(content)

  json_xml.write(content)

def xml_start_tag(dirty_tag):
  
  tag = clean_tag(dirty_tag)

  start_tag = '<' + tag + ' el_name="' + tag + '"' + '>'

  json_xml.write(start_tag)

def xml_end_tag(dirty_tag):
  
  tag = clean_tag(dirty_tag)

  end_tag = '</' + tag + '>\n'

  json_xml.write(end_tag)

def fetch_object(obj_dict, obj_key):

  object = obj_dict[obj_key][0]

  return object

def dict_update(dict, key, value):

  try:
    dict[key].append(value)
  except:
    dict[key] = [value]

def get_json_type(element):

    if isinstance(element, str):
      el_type = 'String'
    elif isinstance(element, dict):
      el_type = 'Object'
    elif isinstance(element, int):
      el_type = 'Number'
    elif isinstance(element, float):
      el_type = 'Number'
    elif isinstance(element, bool):
      el_type = 'Boolean'
    elif isinstance(element, list):
      el_type = 'Array'
    else:
      element = 'Null'
      el_type = 'String'

    return(el_type)

def init_main():

  parameters = len(sys.argv)-1
  if parameters == 0:
    print('No parameters, exiting...')
    sys.exit(1)
  else:
    file_name = sys.argv[1]

  try:
    json_file = open(file_name, 'rt')
  except Exception as file_error:
    print('Open json file failed!') 
    print(file_error.args)
    sys.exit(1)

  try:
    content = json.load(json_file)
  except Exception as json_error:
    print('Loads json file failed!') 
    print(json_error.args)
    sys.exit(1)

  return(content)

def exit_main(json_log):

  xml_set = end_tags.pop()
  tag = xml_set[1]
  xml_end_tag(tag)
  print(xml_set, end_tags)
  json_log.close()
  json_xml.close()

input_file_name = sys.argv[1]
input_name = input_file_name.split('.json')
file_name = input_name[0]
end_tags = []

try:
  json_decompose_log = file_name + '.log'
  json_log = open(json_decompose_log, 'wt')
  json_log.write(file_name + '\n')
except Exception as output_error:
  print('Open xml file failed!') 
  print(output_error.args)
  sys.exit(1)

xml_header = "<?xml version='1.0' encoding='utf-8'?>"

try:
  json_decomposed_xml = file_name + '.xml'
  json_xml = open(json_decomposed_xml, 'wt')
  json_xml.write(xml_header + '\n')
except Exception as output_error:
  print('Open xml file failed!') 
  print(output_error.args)
  sys.exit(1)

id_file_name = j2.Dict(j2_seed, j2_parent, file_name, file_name)
dict_update(j2_objects, j2_seed, id_file_name )
tag = file_name
xml_start_tag(tag)
xml_set = (j2_seed, tag)
end_tags.append(xml_set)
print(j2_objects, j2_objects[0][0])
first_entry = fetch_object(j2_objects, 0)
j2_seed += 1
print('first_entry ', first_entry)

main()
