import keychain

def get_install_id():
    # Keychain'da saqlangan install_id qidiradi
    try:
        install_id = keychain.get_password('com.example.app', 'install_id')
        return install_id
    except Exception as e:
        # Keychain'da saqlangan install_id topilmadi
        return None

def set_install_id(install_id):
    # Keychain'da install_id saqlaydi
    keychain.set_password('com.example.app', 'install_id', install_id)

def persist_install_id(install_id):
    # Install_idni Keychain'da saqlaydi
    set_install_id(install_id)

def retrieve_install_id():
    # Keychain'dan install_id olib keladi
    install_id = get_install_id()
    if install_id is not None:
        return install_id
    else:
        # Install_id topilmadi, yangi install_id yaratadi
        install_id = 'yangi_install_id'
        persist_install_id(install_id)
        return install_id
```

Kodni ishlatish uchun quyidagilar qilishingiz mumkin:

```python
install_id = retrieve_install_id()
print(install_id)
