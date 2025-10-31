name = input("write a name:")
if len(name) < 3:
    print('the name is to short!you should be>3 characters.')
elif len(name) > 24:
    print('the name is to long!you should be<24 characters.')
elif len(name) > 3 and len(name) <24:
    print(f"the name ",'"',name,'"',"is goob!")