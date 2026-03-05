from randomuser import RandomUser
import pandas as pd

def get_users():
    """
    Fetches 10 random users from the RandomUser API 
    and returns them as a structured Pandas DataFrame.
    """
    users = []
     
    # Generate 10 random user objects
    for user in RandomUser.generate_users(10):
        # Extract specific data from each user object into a dictionary
        users.append({
            "Name": user.get_full_name(),
            "Gender": user.get_gender(),
            "City": user.get_city(),
            "State": user.get_state(),
            "Email": user.get_email(), 
            "DOB": user.get_dob(),
            "Picture": user.get_picture()
        })
      
    # Convert the list of dictionaries into a table (DataFrame)
    return pd.DataFrame(users)

# --- This part runs the code when you execute the script ---
if __name__ == "__main__":
    # 1. Call the function and store the result
    df1 = get_users()
    
    # 2. Display the first few rows in the terminal
    print("Successfully generated random users:")
    print(df1.head())
    
    # 3. Optional: Save the data to a CSV file automatically
    df1.to_csv("my_random_users.csv", index=False)
    print("\nData also saved to 'my_random_users.csv'")