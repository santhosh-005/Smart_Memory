from email_processor import process_email
from neo4j_client import close_connection

def main():
    # Example emails to simulate your use case
    # email1 = {"title": "Q3 Marketing Project Report", "body": "Hello team, This is a follow-up on the Q3 marketing project. I've attached the latest report. Best, Alice"}
    # email2 = {"title": "Re: Q3 Marketing Project Report", "body": "Hi Alice, Thanks for the report. I have a few questions about the budget section. Regards, Bob"}
    # email3 = {"title": "Company Picnic Reminder", "body": "Just a reminder that the company-wide picnic is this Friday. Please RSVP."}
    # email4 = {"title": "Water Delivery Arrived!", "body": "The water delivery has arrived. Please make sure to collect it from the reception."}
    # email5 = {"title": "Hey Mugilan", "body": "Hi, Mugilan, HOW ARE YOU? I hope you are doing great! Let me know when we can catch up."}
    email5 = {"title": "RE: Hey Mugilan", "body": "Hi Mugilan, Following up on the last email, I wanted to check in and see how you are doing. Let me know when we can catch up."}

    try:
        # Run the process for each email sequentially
        process_email(title=email5['title'], body=email5['body'])
        # process_email(title=email2['title'], body=email2['body'])
        # process_email(title=email3['title'], body=email3['body'])
        # process_email(title=email4['title'], body=email4['body'])
    except Exception as e:
        print(f"Error: {e}")
    finally:
        # Cleanly close the database connection
        close_connection()
        print("\n--- All emails processed. ---")

if __name__ == "__main__":
    main()