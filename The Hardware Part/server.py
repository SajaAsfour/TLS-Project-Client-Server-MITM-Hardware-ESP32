from flask import Flask, request
import time
import matplotlib
matplotlib.use('Agg')  
import matplotlib.pyplot as plt

app = Flask(__name__)
times = []
values = []

@app.route('/sensor', methods=['POST'])
def sensor():
    data = request.json
    times.append(time.time())
    values.append(data['obstacle'])

    plt.clf()
    plt.plot(times, values, marker='o', color='blue', linestyle='-')
    plt.xlabel("Time")
    plt.ylabel("Obstacle")
    plt.savefig("plot.png")  

    return "OK", 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=443,
            ssl_context=('cert.pem', 'key.pem'))