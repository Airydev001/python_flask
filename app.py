from flask import Flask, request

app = Flask(__name__)

@app.route('/')
def hello_world():
    course = request.args['course']
    rating = request.args.get('rating', 'No rating provided')
    return {"message": f"{course} with rating {rating}"}
   
if __name__ == '__main__':
    app.run(debug=True)
