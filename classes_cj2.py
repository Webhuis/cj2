#!/bin/env python

class IterClass(type):
  def __init__(classobject, classname, baseclasses, attrs):
      pass
  def __iter__(cls):
      return iter(cls._allObjects)

class Container(object):
  _allObjects = []
  __metaclass__ = IterClass

  def __init__(self, seed, parent, key, element):
    self._allObjects.append(self)
    self.seed = seed
    self.key = key
    self.parent = parent
    self.element = element
  
  def get_container(self):
    seed = self.seed
    parent = self.parent
    key = self.key
    element = self.element
    return self.seed, self.parent, self.key, self.element
  
  def get_content(self):
    key = self.key
    element = self.element
    return self.key, self.element
  
  def set_host_lun(self, lun):
    self.parent.append(parent)

class String(Container):
  _allObjects = []
  __metaclass__ = IterClass

  def __init__(self, seed, parent, key, element):
    self._allObjects.append(self)
    super().__init__(seed, parent, key, element)

class Int(Container):
  _allObjects = []
  __metaclass__ = IterClass

  def __init__(self, seed, parent, key, element):
    self._allObjects.append(self)
    super().__init__(seed, parent, key, element)

class Dict(Container):
  _allObjects = []
  __metaclass__ = IterClass

  def __init__(self, seed, parent, key, element):
    self._allObjects.append(self)
    super().__init__(seed, parent, key, element)

  def decompose(self, seed, parent, element):
    query = 'select * from {}.{}'.format(schema_name, backup_table)
    db_cursor.execute(query)
    work_list = db_cursor.fetchall()
    #work_list = []
    #for row in curs_tables:
    #  tables_list.append(row[0])
    return work_list


class Bool(Container):
  _allObjects = []
  __metaclass__ = IterClass

  def __init__(self, seed, parent, key, element):
    self._allObjects.append(self)
    super().__init__(seed, parent, key, element)

class List(Container):
  _allObjects = []
  __metaclass__ = IterClass

  def __init__(self, seed, parent, key, element):
    self._allObjects.append(self)
    super().__init__(seed, parent, key, element)

class NoNe(Container):
  _allObjects = []
  __metaclass__ = IterClass

  def __init__(self, seed, parent, key, element):
    self._allObjects.append(self)
    super().__init__(seed, parent, key, element)
