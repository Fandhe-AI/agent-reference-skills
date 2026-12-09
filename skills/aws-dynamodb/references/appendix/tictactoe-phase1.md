---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/TicTacToe.Phase1.html
---

# Step 1: Deploy and test locally

## Signature / Usage

In this step you download, deploy, and test the Tic-Tac-Toe game application on your local computer. Instead of using the Amazon DynamoDB web service, you will download DynamoDB to your computer, and create the required table there.

### 1.1: Download and install the required packages

You will need the following to test this application locally:
- Python
- Flask (a microframework for Python)
- AWS SDK for Python (Boto)
- DynamoDB running on your computer
- Git

To get these tools, do the following:

1. Install Python. For step-by-step instructions, see [Download Python](https://www.python.org/downloads/).

   The Tic-Tac-Toe application has been tested using Python version 2.7.

1. Install Flask and AWS SDK for Python (Boto) using the Python Package Installer (PIP):
   - Install PIP.

     For instructions, see [Install PIP](http://pip.readthedocs.org/en/stable/installing/). On the installation page, choose the **get-pip.py** link, and then save the file. Then open a command terminal as an administrator, and enter the following at the command prompt.

     ```python
     python.exe get-pip.py
     ```

      On Linux, you don't specify the `.exe` extension. You only specify `python get-pip.py`.
   - Using PIP, install the Flask and Boto packages using the following code.

     ```python
     pip install Flask
     pip install boto
     pip install configparser
     ```

1. Download DynamoDB to your computer. For instructions on how to run it, see [Setting up DynamoDB local (downloadable version)](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DynamoDBLocal.html).

1. Download the Tic-Tac-Toe application:

   1. Install Git. For instructions, see [git downloads](http://git-scm.com/downloads).

   1. Run the following code to download the application.

      ```
      git clone https://github.com/awslabs/dynamodb-tictactoe-example-app.git
      ```

### 1.2: Test the game application

To test the Tic-Tac-Toe application, you need to run DynamoDB locally on your computer.

**To run the tic-tac-toe application**

1. Start DynamoDB.

1. Start the web server for the Tic-Tac-Toe application.

   To do so, open a command terminal, navigate to the folder where you downloaded the Tic-Tac-Toe application, and run the application locally using the following code.

   Adapted (not in the official docs): the no-break space (U+00A0) between `application.py` and `--mode` is replaced with a normal space.

   ```
   python.exe application.py --mode local --serverPort 5000 --port 8000
   ```

   On Linux, you don't specify the `.exe` extension.

1. Open your web browser, and enter the following.

   ```
   http://localhost:5000/
   ```

   The browser shows the home page.

1. Enter **user1** in the **Log in** box to log in as user1.
> [!NOTE]
> This example application does not perform any user authentication. The user ID is only used to identify players. If two players log in with the same alias, the application works as if you are playing in two different browsers.

1. If this is your first time playing the game, a page appears requesting you to create the required table (`Games`) in DynamoDB. Choose **CREATE TABLE**.

1. Choose **CREATE** to create the first tic-tac-toe game.

1. Enter **user2** in the **Choose an Opponent** box, and choose **Create Game\!**

   Doing this creates the game by adding an item in the `Games` table. It sets the game status to `PENDING`.

1. Open another browser window, and enter the following.

   ```
   http://localhost:5000/
   ```

   The browser passes information through cookies, so you should use incognito mode or private browsing so that your cookies don't carry over.

1. Log in as user2.

   A page appears that shows a pending invitation from user1.

1. Choose **accept** to accept the invitation.

   The game page appears with an empty tic-tac-toe grid. The page also shows relevant game information such as the game ID, whose turn it is, and game status.

1. Play the game.

For each user move, the web service sends a request to DynamoDB to conditionally update the game item in the `Games` table. For example, the conditions make sure that the move is valid, the square that the user chose is available, and that it was the turn of the user who made the move. For a valid move, the update operation adds a new attribute corresponding to the selection on the board. The update operation also sets the value of the existing attribute to the user who can make the next move.

On the game page, the application makes asynchronous JavaScript calls every second, for up to 5 minutes, to check if the game state in DynamoDB has changed. If it has, the application updates the page with new information. After 5 minutes, the application stops making the requests, and you need to refresh the page to get updated information.

## Notes

- End of support: Python 2.7 and Boto (used by this sample) have reached end of support; do not use these versions for new work.
- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/TicTacToe.Phase1.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/TicTacToe.Phase1.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- The in-page `Topics` list of the source is not reproduced.
- Adapted (not in the official docs): the source command has a no-break space (U+00A0) between `application.py` and `--mode`, so a shell passes `application.py --mode` as one argument. It is replaced with a normal space; the application's README (https://github.com/awslabs/dynamodb-tictactoe-example-app/blob/9bfea06fc99bc79364cb0c801988813eaf5c633e/README.md, commit 9bfea06, retrieved 2026-12-09) shows `--mode` as a separate option of `python application.py`.
- The figures (images) of the source are not reproduced.
- The source states that the application has been tested with Python version 2.7 and uses the AWS SDK for Python (Boto) (`pip install boto`), not Boto3. The `get-pip.py` step is a manual download and save of the file followed by running it, as in the source.

## Related

- [tictactoe](./tictactoe.md)
- [tictactoe-phase2](./tictactoe-phase2.md)
- [appendix](./README.md)
