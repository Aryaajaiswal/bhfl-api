from flask import Flask, request, jsonify
from flask_cors import CORS
import os
from dotenv import load_dotenv
from utils.validation import validate_bfhl_request
from utils.math_utils import generate_fibonacci, filter_primes, calculate_lcm, calculate_hcf
from services.ai_service import AIService

# Load environment variables
load_dotenv()

app = Flask(__name__)
CORS(app)

# Configuration
OFFICIAL_EMAIL = os.getenv('OFFICIAL_EMAIL', 'your.email@chitkara.edu.in')

# Initialize AI service
ai_service = AIService()


@app.route('/health', methods=['GET'])
def health():
    """
    GET /health endpoint
    Returns health check status
    """
    return jsonify({
        'is_success': True,
        'official_email': OFFICIAL_EMAIL
    }), 200


@app.route('/bfhl', methods=['POST'])
def bfhl():
    """
    POST /bfhl endpoint
    Handles: fibonacci, prime, lcm, hcf, AI requests
    """
    try:
        # Get JSON data
        data = request.get_json()
        
        # Validate request
        validation = validate_bfhl_request(data)
        
        if not validation['valid']:
            return jsonify({
                'is_success': False,
                'error': validation['error']
            }), validation['status_code']
        
        key = validation['key']
        value = validation['value']
        result_data = None
        
        # Process based on key type
        if key == 'fibonacci':
            result_data = generate_fibonacci(value)
        
        elif key == 'prime':
            result_data = filter_primes(value)
        
        elif key == 'lcm':
            result_data = calculate_lcm(value)
        
        elif key == 'hcf':
            result_data = calculate_hcf(value)
        
        elif key == 'AI':
            try:
                result_data = ai_service.get_answer(value)
            except Exception as e:
                return jsonify({
                    'is_success': False,
                    'error': str(e)
                }), 503
        
        # Success response
        return jsonify({
            'is_success': True,
            'official_email': OFFICIAL_EMAIL,
            'data': result_data
        }), 200
    
    except Exception as e:
        print(f"Error in /bfhl: {e}")
        return jsonify({
            'is_success': False,
            'error': 'Internal server error'
        }), 500


@app.errorhandler(404)
def not_found(e):
    """Handle 404 errors"""
    return jsonify({
        'is_success': False,
        'error': 'Endpoint not found'
    }), 404


@app.errorhandler(500)
def internal_error(e):
    """Handle 500 errors"""
    return jsonify({
        'is_success': False,
        'error': 'Internal server error'
    }), 500


if __name__ == '__main__':
    port = int(os.getenv('PORT', 3000))
    app.run(host='0.0.0.0', port=port, debug=False)
