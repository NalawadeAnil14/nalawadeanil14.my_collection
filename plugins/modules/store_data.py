#!/usr/bin/python
import json
from ansible.module_utils.basic import AnsibleModule
import sys

DOCUMENTATION = '''
---
module: store_data
short_desciption: This module is used to store userdata in file
description : 
  - User provided data using ansible module option get stored in text file.

options: 
  name:
    description: 
      - Name of user that you want to store
    required: true
    type: str

  age:
    description: 
      -  Age of user to store in file
    required: true
    type: int

  path: 
    description: 
      - path of file where you want to store userdata.
    required: false
    type: string 
    
author: Anil Nalawade
'''

EXAMPLES = '''
# To store user data
- name: Store user data 
  nalawadeanil14.my_collection.store_data:
    name: Anil
    age: 28
    path: userdata.txt
'''

from ansible.module_utils.basic import AnsibleModule
import os


def main():

    module = AnsibleModule(
        argument_spec=dict(
            name=dict(type="str", required=True),
            age=dict(type="int", required=True),
            path=dict(type="str", default="/tmp/users.txt"),
        ),
        supports_check_mode=True,
    )

    name = module.params["name"]
    age = module.params["age"]
    path = module.params["path"]

    changed = False
    user_found = False
    updated_lines = []

    if os.path.exists(path):
        with open(path, "r") as f:
            lines = f.readlines()
    else:
        lines = []

    for line in lines:

        line = line.strip()

        if not line:
            continue

        parts = [x.strip() for x in line.split(",", 1)]

        if len(parts) != 2:
            updated_lines.append(line)
            continue

        existing_name = parts[0]
        existing_age = parts[1]

        if existing_name == name:
            user_found = True

            if existing_age == str(age):
                updated_lines.append(f"{name}, {age}")
            else:
                updated_lines.append(f"{name}, {age}")
                changed = True
        else:
            updated_lines.append(line)

    if not user_found:
        updated_lines.append(f"{name}, {age}")
        changed = True

    if module.check_mode:
        module.exit_json(changed=changed, msg="Changes would be made")

    if changed:
        with open(path, "w") as f:
            for line in updated_lines:
                f.write(line + "\n")

        if user_found:
            module.exit_json(changed=True, msg="User updated")
        else:
            module.exit_json(changed=True, msg="User added")

    module.exit_json(changed=False, msg="User already present with same age")


if __name__ == "__main__":
    main()

        
