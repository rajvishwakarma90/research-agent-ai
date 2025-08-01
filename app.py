from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/query', methods=['POST'])
def query_index():
    data = request.json
    question = data.get("question", "")

    # Placeholder logic: Replace this with actual IBM Granite API logic
    if "literature" in question.lower():
        answer = "I found several relevant research papers related to your query."
    else:
        answer = "This would be answered by IBM Granite based on the vector index."

    return jsonify({
        "question": question,
        "answer": answer
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
