from storage import load_contacts, save_contacts
from validator import validate_name, validate_phone, validate_email

def show_menu():
    print("\n===== GESTOR DE CONTACTOS (PYTHON) =====")
    print("1. Agregar contacto")
    print("2. Listar contactos")
    print("3. Editar contacto")
    print("4. Eliminar contacto")
    print("0. Salir")

def add_contact(contacts):
    name = input("Nombre: ").strip()
    phone = input("Teléfono: ").strip()
    email = input("Email: ").strip()

    if not validate_name(name):
        print("❌ Nombre inválido")
        return
    if not validate_phone(phone):
        print("❌ Teléfono inválido")
        return
    if not validate_email(email):
        print("❌ Email inválido")
        return

    contacts.append({
        "name": name,
        "phone": phone,
        "email": email
    })
    save_contacts(contacts)
    print("✅ Contacto agregado")

def list_contacts(contacts):
    if not contacts:
        print("📭 No hay contactos")
        return
    print("\n--- LISTA DE CONTACTOS ---")
    for idx, c in enumerate(contacts, start=1):
        print(f"{idx}. {c['name']} | {c['phone']} | {c['email']}")

def edit_contact(contacts):
    list_contacts(contacts)
    if not contacts:
        return

    index = input("Número del contacto a editar: ").strip()
    if not index.isdigit():
        print("❌ Entrada inválida")
        return

    index = int(index) - 1
    if index < 0 or index >= len(contacts):
        print("❌ Contacto no encontrado")
        return

    name = input("Nuevo nombre (Enter para mantener): ").strip()
    phone = input("Nuevo teléfono (Enter para mantener): ").strip()
    email = input("Nuevo email (Enter para mantener): ").strip()

    if name:
        if not validate_name(name):
            print("❌ Nombre inválido")
            return
        contacts[index]["name"] = name

    if phone:
        if not validate_phone(phone):
            print("❌ Teléfono inválido")
            return
        contacts[index]["phone"] = phone

    if email:
        if not validate_email(email):
            print("❌ Email inválido")
            return
        contacts[index]["email"] = email

    save_contacts(contacts)
    print("✅ Contacto actualizado")

def delete_contact(contacts):
    list_contacts(contacts)
    if not contacts:
        return

    index = input("Número del contacto a eliminar: ").strip()
    if not index.isdigit():
        print("❌ Entrada inválida")
        return

    index = int(index) - 1
    if index < 0 or index >= len(contacts):
        print("❌ Contacto no encontrado")
        return

    contacts.pop(index)
    save_contacts(contacts)
    print("🗑️ Contacto eliminado")

def main():
    contacts = load_contacts()
    while True:
        show_menu()
        option = input("Selecciona una opción: ").strip()

        if option == "1":
            add_contact(contacts)
        elif option == "2":
            list_contacts(contacts)
        elif option == "3":
            edit_contact(contacts)
        elif option == "4":
            delete_contact(contacts)
        elif option == "0":
            print("👋 Saliendo...")
            break
        else:
            print("⚠️ Opción inválida")

if __name__ == "__main__":
    main()
1