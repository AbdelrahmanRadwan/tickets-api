from flask import Flask, jsonify, request
from tickets_system.tickets_system import TicketsSystem

app = Flask(__name__)
tickets_system = TicketsSystem()


@app.route('/', methods=['GET'])
def heartbeat():
    """
    A dummy route to check if the endpoints are up or not!
    :return:
    """
    return jsonify({})


@app.route('/ticket', methods=['GET'])
def get_ticket():
    """
    Retrieve a ticket by id, or all tickets when no id is provided.
    """
    ticket_id = request.args.get('id')
    response = tickets_system.get_ticket(ticket_id)
    if ticket_id is not None and not response:
        return jsonify(response), 404
    return jsonify(response)


@app.route('/ticket', methods=['POST'])
def add_ticket():
    """
    Add/generate a new ticket in the system.
    """
    response = tickets_system.add_ticket()
    return jsonify(response), 201


@app.route('/ticket/invalidate', methods=['PUT'])
def invalidate_ticket():
    """
    Invalidate an existing ticket by id.
    """
    ticket_id = request.args.get('id')
    response = tickets_system.invalidate_ticket(ticket_id)
    if not response:
        return jsonify(response), 404
    return jsonify(response)


@app.route('/ticket/validate', methods=['PUT'])
def validate_ticket():
    """
    Validate an existing ticket by id.
    """
    ticket_id = request.args.get('id')
    response = tickets_system.validate_ticket(ticket_id)
    if not response:
        return jsonify(response), 404
    return jsonify(response)


if __name__ == '__main__':
    app.run(debug=False, port=8080, host='0.0.0.0')  # Running on http://0.0.0.0:8080/
