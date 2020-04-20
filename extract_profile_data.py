import requests, sys

if len(sys.argv) != 2:
	print("incorrect script usage!")
	sys.exit()

cookie_data = '_ga=GA1.2.1981750526.1529171459,_gid=GA1.2.1160973301.1529171459,_rails-foundation_session=Y2M0UFArTHhBbEErWVRmaitzOVo2UlJGdnlyQWN2eUZrRGtVbTNuQ2QwWjNPQ2hURUZIVDRTbUVWVTZMSnVRbmIzNE16Y0NpdUFXUG9qclZhN3hTbjBXN3BGWmVDdlBZRzdlZm5aMzNhK2NDcDlzNGh2dmhUMXZyakNqcHlwR3pqc3R1YkxxSUtiV0h1VDdWU3kzeHJva1l4M2NTOWJZRXNpUGF6VENUdWEvN1QwQ213T3h4VXF4ekt6ZldJWWEwK01aNUUxSjZabkhpWXFQVmhIRWVYWU9pYVlIaVRzQy9WOXdtcFFmbmM2R25iQXFCNUFtaEJLZFlDckRjdXdXRC0tY3EzVEhSK3EvUGZiQmY1K1FGbzN3QT09--96b9c0e1c3b8b449bd19eb78704433d1f8296034'
cookie = dict(e.split('=') for e in cookie_data.split(','))

url = 'http://70.32.24.173/profiles/%s' % sys.argv[1]
result = requests.get(url, cookies=cookie)
print(result.text)
