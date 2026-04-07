import socket
import sys
def search(domain,domail_list):
    try:
        with open(domain_list,'r') as file:
            for line in file:
                sub = line.strip() # strip the every line by "" (space )
                full_domain = f"{sub}.{domain}"
                try:
                    ip = socket.gethostbyname(full_domain)
                    print(f"{full_domain} Found ! , IP :- {ip}")
                except socket.gaierror:
                    # socket gaierror mains DNS  did't found domain name 
                    # if no one host found then skip 
                    pass
    except FileNotFoundError as e:
        print(f"{domail_list} Not Found ! ")
        print("Please Retry ! ")

if __name__ == "__main__":
    if len(sys.argv) <3:
        print("Usage :-  $ python web-subdomain.py <web url> <domain>")
    else:
        domain = sys.argv[1]
        domain_list = sys.argv[2]
        search(domain,domain_list)