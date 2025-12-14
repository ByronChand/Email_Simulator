# Email Simulation System

This project implements a **simple email system simulation** in Python, allowing users to send, receive, read, list, and delete emails. The system is built using object-oriented programming principles and simulates basic email operations with timestamps and read/unread statuses.

---

## Table of Contents

1. [Project Overview](#project-overview)
2. [Features](#features)
3. [Classes and Methods](#classes-and-methods)

   * [Email Class](#email-class)
   * [User Class](#user-class)
   * [Inbox Class](#inbox-class)
4. [Usage](#usage)
5. [Example Workflow](#example-workflow)
6. [Extensibility](#extensibility)

---

## Project Overview

This project models a simplified email system where users can:

* Send emails to other users
* Receive and store emails in their inbox
* Read emails, which marks them as "read"
* List all emails in their inbox
* Delete emails from their inbox

The system keeps track of the **sender, receiver, subject, body, timestamp**, and **read/unread status** of each email.

---

## Features

* **Timestamped emails**: Each email stores the exact time it was created.
* **Read/unread tracking**: Emails start as unread and are marked as read when opened.
* **Inbox management**: Users can list, read, and delete emails from their inbox.
* **User-to-user email sending**: Users interact through the `send_email` method.
* **Friendly console output**: The system prints clear messages when sending, reading, or deleting emails.

---

## Classes and Methods

### Email Class

Represents a single email with all its properties.

**Attributes:**

* `sender` → User object who sent the email
* `receiver` → User object who will receive the email
* `subject` → Email subject line
* `body` → Email body text
* `timestamp` → Date and time the email was created (`datetime.datetime.now()`)
* `read` → Boolean indicating if the email has been read

**Methods:**

* `mark_as_read()` → Marks the email as read (`self.read = True`)
* `display_full_email()` → Prints the full email details (from, to, subject, timestamp, body) and marks it as read
* `__str__()` → Returns a string representation of the email with its status (Read/Unread), sender, subject, and timestamp

---

### User Class

Represents a user in the system. Users can send and manage emails through their inbox.

**Attributes:**

* `name` → Name of the user
* `inbox` → Instance of the `Inbox` class that stores the user’s emails

**Methods:**

* `send_email(receiver, subject, body)` → Sends an email to another user and appends it to their inbox
* `check_inbox()` → Lists all emails in the user’s inbox
* `read_email(index)` → Reads a specific email by its index in the inbox
* `delete_email(index)` → Deletes a specific email by its index in the inbox

---

### Inbox Class

Represents a user’s email inbox. Handles storage and management of emails.

**Attributes:**

* `emails` → List of `Email` objects

**Methods:**

* `receive_email(email)` → Adds a new email to the inbox
* `list_emails()` → Lists all emails in the inbox with their status and subject
* `read_email(index)` → Opens and displays the full email content for a given index
* `delete_email(index)` → Deletes an email at the specified index

**Notes on Indexing:**
Emails are listed starting from 1 for user-friendliness. Internally, the class adjusts for zero-based indexing when accessing the list.

---

## Usage

1. Create `User` objects:

```python
alice = User("Alice")
bob = User("Bob")
```

2. Send an email from one user to another:

```python
alice.send_email(bob, "Hello", "Hi Bob, how are you?")
```

3. Check inbox for a user:

```python
bob.check_inbox()
```

4. Read a specific email by index:

```python
bob.read_email(1)
```

5. Delete an email by index:

```python
bob.delete_email(1)
```

---

## Example Workflow

```python
def main():
    tory = User('Tory')
    ramy = User('Ramy')
    
    tory.send_email(ramy, 'Hello', 'Hi Ramy, just saying hello!')
    ramy.send_email(tory, 'Re: Hello', 'Hi Tory, hope you are fine.')
    
    ramy.check_inbox()
    ramy.read_email(1)
    ramy.delete_email(1)
    ramy.check_inbox()

if __name__ == '__main__':
    main()
```

**Output:**

```
Email sent from Tory to Ramy!

Email sent from Ramy to Tory!


Ramy's Inbox:
1. [Unread] From: Tory | Subject: Hello | Time: 2025-12-13 12:00

--- Email ---
From: Tory
To: Ramy
Subject: Hello
Received: 2025-12-13 12:00
Body: Hi Ramy, just saying hello!
------------

Email deleted.

Ramy's Inbox:
Your inbox is empty.
```

---

## Extensibility

This project is designed to be **easily extendable**. Possible enhancements include:

* Adding CC and BCC fields
* Supporting attachments
* Filtering and searching emails
* Marking emails as important or starred
* GUI or web-based interface