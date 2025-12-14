import datetime

class Email:
    def __init__(self, sender, receiver, subject, body):
        self.sender = sender
        self.receiver = receiver
        self.subject = subject
        self.body = body
        self.timestamp = datetime.datetime.now() # use datetime.datetime.now() to assign current time to a variable
        self.read = False

    # marks self.read to True to signify that it has been read.
    def mark_as_read(self):
        self.read = True

    # Marks message as read then prints the email contents using the provided attributes above
    def display_full_email(self):
        self.mark_as_read()
        print('\n--- Email ---')
        print(f'From: {self.sender.name}')
        print(f'To: {self.receiver.name}')
        print(f'Subject: {self.subject}')
        print(f"Received: {self.timestamp.strftime('%Y-%m-%d %H:%M')}") # Use object.strftime('%Y for Year, %m for month, etc') to choose how you want the timestamp to be displayed.
        print(f'Body: {self.body}')
        print('------------\n')

    def __str__(self):
        status = 'Read' if self.read == True else 'Unread' # Marks it as Read if self.read is True if it's set to False, email is marked as Unread
        return f'[{status}] From: {self.sender.name} | Subject: {self.subject} | Time: {self.timestamp.strftime('%Y-%m-%d %H:%M')}'

class User:
    def __init__(self, name):
        self.name = name
        self.inbox = Inbox()

    def send_email(self, receiver, subject, body):
        email = Email(sender=self, receiver=receiver, subject=subject, body=body) # Use Email class to create a timestamped message with other info and assign it to the variable email.
        receiver.inbox.receive_email(email) # receiver.inbox calls receive_email method in Inbox class and uses the email variable above to append it to their email.
        print(f'Email sent from {self.name} to {receiver.name}!\n') # pass in a user object for the reciever and self and you'll be able to acces using .inbox and .name

    def check_inbox(self):
        print(f'\n{self.name}\'s Inbox:')
        self.inbox.list_emails() # checks inbox by using list_emails() method from Inbox class to list emails

    def read_email(self, index):
        self.inbox.read_email(index) # reads inbox by using read_email() method from Inbox Class. needs an index

    def delete_email(self, index):
        self.inbox.delete_email(index)  # deletes inbox by using delete_email() method from Inbox Class. needs an index

class Inbox:
    def __init__(self):
        self.emails = [] # Create blank list
    
    def receive_email(self, email):
        self.emails.append(email) # appends emails to list list above

    def list_emails(self):
        
        # If inbox is empty print message then exit out of function.
        if not self.emails:
            print('Your inbox is empty.\n')
            return
        
        # Prints email by indexing them using enumerate. prints them starting from 1. Example: 1. Email_Name
        print('\nYour Emails:')
        for i, email in enumerate(self.emails, start=1):
            print(f'{i}. {email}')

    def read_email(self, index):
        if not self.emails:
            print('Inbox is empty.\n')
            return
        
        actual_index = index - 1 # because we started index at 1 we have to subtract it by 1 to get the actual index
        
        # If index is less than zero or greater than or equal to the length of emails it will give an invalid error.
        if actual_index < 0 or actual_index >= len(self.emails):
            print('Invalid email number.\n')
            return
        
        # Goes into the specific email in your email list and uses the display_full_email() method from the Email class to display the contents of the message
        self.emails[actual_index].display_full_email()

    def delete_email(self, index):

        if not self.emails:
            print('Inbox is empty.\n')
            return
        
        actual_index = index - 1

        if actual_index < 0 or actual_index >= len(self.emails):
            print('Invalid email number.\n')
            return
        
        # This deletes the email you specified using the correct index. Prints a message saying email was deleted as well.
        del self.emails[actual_index]
        print('Email deleted.\n')

def main():
    tory = User('Tory') # creating a user object
    ramy = User('Ramy') # creating a user object
    tory.send_email(ramy, 'Hello', 'Hi Ramy, just saying hello!') # using send_email function from User class. self is defined when we use tory so we only focus on the rest of the parameters such as (receiver, subject, body)
    ramy.send_email(tory, 'Re: Hello', 'Hi Tory, hope you are fine.')
    ramy.check_inbox()
    ramy.read_email(1)
    ramy.delete_email(1)
    ramy.check_inbox()


# Makes it so that these classes work only in this project.
if __name__ == '__main__':
    main()



# Tests Feel free to uncomment and try them out!!

#email_obj = Email('alice@example.com', 'bob@example.com', 'Hello', 'Hi Bob!')
#print(email_obj.sender)
#print(email_obj.subject)
#print(email_obj.read)
#email_obj.mark_as_read()
#print(email_obj.read)



#alice = User("Alice")
#bob = User("Bob")

#alice.send_email(bob, "Hello", "Hi Bob, how are you?")

#print(len(bob.inbox.emails))

