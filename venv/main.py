from flask import Flask,request

app = Flask(__name__)

@app.route("/")
def home():
    return {"message": "Hello, Flask!"}

@app.route("/greet")
def greet():
    name=request.args.get("name")
    return { "message": f"Hello {name}, welcome to our feedback portal!" }

@app.route("/post-feedback",methods=['POST'])
def feedback():
    data=request.json
    name = data.get('name')
    message = data.get('message')
    rating = data.get('rating')

    return { "status": "success", "message": f"Thank you {name} for your feedback! Your rating: {rating}."
         }

@app.route("/location")
def getLocation():
    city=request.args.get("location")
    return { "message": f"You're checking data for {city}." }


@app.route("/add-numbers",methods=['POST'])
def addNumber():
    data=request.json
    num1 = data.get('num1')
    num2 = data.get('num2')
    result=num1+num2

    return { "result":f"{result}"
         }


@app.route("/book-review",methods=['POST'])
def bookReview():
    data=request.json
    book_name = data.get('book_name')
    rating = data.get('rating')

    return { "message": f"Thanks for reviewing {book_name}. Your rating: {rating}"}

@app.route("/contact-form",methods=['POST'])
def contactForm():
    data=request.json
    name = data.get('name')
    email = data.get('email')
    message=data.get('message')

    return { "reply": f"Thanks {name}, we’ll contact you soon at {email}." }

@app.route("/convert-temp")
def convertTemp():
    temp=request.args.get("temp")
    result=float(temp) *1.8+32
    return { "temp": f"{result}"}


@app.route("/billing", methods=['POST'])
def billing():
    data = request.json
    item_name = data.get('item_name')
    unit_price = float(data.get('unit_price'))  
    quantity = int(data.get('quantity'))        
    total_amount = unit_price * quantity

    return { "item_name": f"{item_name}", "total_amount": f"{total_amount}" }

@app.route("/goals")
def getGoal():
    goal_count=request.args.get("goals")
    goal_count = int(goal_count)
    return {"goal_count":f"{goal_count}"}

@app.route("/emergency", methods=['POST'])
def emergency():
    data = request.json
    name = data.get('name')
    issue =data.get('issue')  
    location = data.get('location')        
    
    return { "alert": f"Help request from {name} at {location}. Issue: {issue}" }


@app.route("/event")
def eventDetails():
    event_name =request.args.get("event_name")
    date =request.args.get("date")
    return { "confirmation": f"{event_name} is scheduled on {date}" }


@app.route("/delete-item",methods=['POST'])
def deleteItem():
    data=request.json
    item_name =data.get("item_name")
    return { "message": f"{item_name} has been removed." }



if __name__ == "__main__":
    app.run(debug=True)
