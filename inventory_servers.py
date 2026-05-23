#!/usr/bin/python3

"""
    Program name: inventory_servers.py
    Purpose: extract data from a CSV file, modify it as request by user, write the data to a json file
    Author: Yueyang Sun
    Date: 5/21/2026
    Version: 1
"""

import sys
import csv
import json

HOSTS_CSV = "hosts.csv"
HOSTS_JSON = "hosts.json"

########################
# Function definitions #
########################

# Purpose:   Get attribute list.
# Parameter: server data
# Return:    list of attributes
def get_keys(server_list):
    return list(server_list[0].keys());

# Purpose:   Find servers based on search criteria.
# Parameter: server data, search criteria
# Return:    matching servers
def search_server(server_list, search_string):
    matching_servers=[];
    for server in server_list:
        if search_string in server.values():
            matching_servers.append(server);
    return matching_servers;

# Purpose:    Write a JSON file.
# Parameters: destination file, server data
# Return:     none
def write_json(output_file, server_data):
    try:
        with open(output_file, "w") as file_w:
            json.dump(server_data, file_w, indent=4);
    except Exception as ex:
        print("fail to write, exception: ", ex);
        print("do not exit - the file is not essential to the program.");
    return None;

# Purpose:   Add server.
# Parameter: server data, server information
# Return:    updated server data
def add_server(server_list, server_info): 
    keys=get_keys(server_list);

    new_server = {};
    for index in range(len(keys)):
        new_server[keys[index]] = server_info[index];
    
    server_list.append(new_server);
    return server_list;

# Purpose:    Read a CSV file.
# Parameters: file path
# Return:     file data as list of dictionaries
def read_csv(input_file):
    data = []
    try:
        with open(input_file, 'r') as csv_file:
            csv_data = csv.DictReader(csv_file)
            for row in csv_data:
                data.append(row)
        return data
    except FileNotFoundError:
        print("File not found. \nExiting program.")
        sys.exit(1)
    except PermissionError:
        print("Permission error. \nExiting program")
        sys.exit(1)
    except OSError as ose:
        print("Cannot open file:", ose, "\nExiting program.")
        sys.exit(1)
    except Exception as e:
        print("Error:", e, "\nExiting program.")
        sys.exit(1)
    return None

# Purpose:   Display menu options.
# Parameter: none
# Return:    none
def show_menu():
    print("\n~ Server Management Menu: ~ \n"
          "\tL - List all servers\n"
          "\tS - Search servers\n"
          "\tA - Add server\n"
          "\tD - Delete server\n"
          "\tQ - Quit\n")
    return

# Purpose:   Get menu option.
# Parameter: prompt
# Return:    selected menu option
def get_menu_option(prompt):
    return input(prompt).upper()

# Purpose:   Get search string.
# Parameter: prompt
# Return:    search criteria
def get_search_string(prompt):
    return input(prompt).lower()

# Purpose:   List all servers based on search criteria.
# Parameter: server data, search criteria
# Return:    none
def list_servers(server_list, key = None):
    for row in server_list:
        if key:
            print( key, ":", row.get(key) )
        else:
            print(row)
    return

# Purpose:   Get server information.
# Parameter: prompt, attributes
# Return:    server information
def get_server_info(prompt, keys):
    server_info = {}
    print(prompt)
    for key in keys:
        server_value = input(key + ": ").lower()
        server_info.update({key:server_value})
    return server_info

# Purpose:   Delete server.
# Parameter: server data, server information
# Return:    updated server data
def delete_server(server_list, row):
    server_list.remove(row)
    return server_list

# Purpose:   Find server based on FQDN.
# Parameter: server data, fqdn
# Return:    matching server or False
def find_fqdn(server_list, fqdn):
    for row in server_list:
        if fqdn in row["hostname"] + "." + row["domain"]:
            return row
    return False

################
# Main program #
################

#get data
server_data = read_csv(HOSTS_CSV)

#get menu selection
show_menu()
menu_option = get_menu_option("Enter menu option: ").upper()

#quit selection
while menu_option != "Q":

    #list all selection
    if menu_option == "L":
        print("\nListing servers.")
        key_list = get_keys(server_data)
        print( "Search criteria options:", key_list )
        search_key = get_search_string("Enter listing criteria: ")
        list_servers(server_data, search_key)

    #search selection
    elif menu_option == "S":
        print("\nReady to search for server.")
        query_str=input("enter a value for one of the attribes of the server you are searching for:");
        query_result_list=search_server(server_data,query_str);
        if(len(query_result_list)==0):
            print("server not found");
        else:
            print("here's a list of servers found");
            for query in query_result_list:
                print(query);
 
    #add server selection
    elif menu_option == "A":
        print("\nReady to add server.")
        keys=get_keys(server_data);
        new_server_values=[];
        for key in keys:
            new_server_values.append(input(f"{key}:"));
        add_server(server_data,new_server_values);
        print("Added", server_data[-1])

    #delete server selection
    elif menu_option == "D":
        print("\nReady to delete server based on FQDN.")
        fqdn = get_search_string("Enter FQDN for server to delete: ")
        row = find_fqdn(server_data, fqdn)
        if row:
            server_data = delete_server(server_data, row)
        else:
            print("Server record does not exist.")

    #invalid selection
    else:
        print("invalid selection!");

    #prompt to ask for selection again
    show_menu()
    menu_option = get_menu_option("Enter menu option: ").upper()

#write to the json file
write_json(HOSTS_JSON, server_data)

#exit message
print("\nExiting server management program.")

