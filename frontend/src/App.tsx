import { useState } from 'react';
import { PredictionForm } from './components/PredictionForm';
import type { PredictionRequest } from './components/PredictionForm'; // 👈 لاحظي كلمة type هنا!
import { predictPrice } from './services/api';

function App() {
  const [predictedPrice, setPredictedPrice] = useState<number | null>(null);
  const [loading, setLoading] = useState<boolean>(false);
  const [error, setError] = useState<string>('');

  const handlePredict = async (data: PredictionRequest) => {
    setLoading(true);
    setError('');
    setPredictedPrice(null);

    try {
      const result = await predictPrice(data);
      setPredictedPrice(result.predicted_price);
    } catch (err: any) {
      setError(err.message || 'حدث خطأ في الاتصال بالسيرفر');
    } finally {
      setLoading(false);
    }
  };

  const formatPrice = (price: number) => {
    if (price >= 1e7) {
      return `${(price / 1e7).toFixed(2)} Crore ₹`;
    } else if (price >= 1e5) {
      return `${(price / 1e5).toFixed(2)} Lakh ₹`;
    }
    return `${price.toLocaleString()} ₹`;
  };

  return (
    <div style={{ backgroundColor: '#f4f6f9', minHeight: '100vh', padding: '40px 20px', fontFamily: 'sans-serif' }}>
      <PredictionForm onSubmit={handlePredict} isLoading={loading} />

      {error && (
        <div style={{ maxWidth: '500px', margin: '20px auto', padding: '15px', background: '#f8d7da', color: '#721c24', borderRadius: '5px', textAlign: 'center' }}>
          {error}
        </div>
      )}

      {predictedPrice !== null && (
        <div style={{ maxWidth: '500px', margin: '20px auto', padding: '20px', background: '#d4edda', color: '#155724', borderRadius: '8px', textAlign: 'center' }}>
          <h3>السعر المتوقع للشقة:</h3>
          <h1 style={{ color: '#28a745', margin: '10px 0' }}>{formatPrice(predictedPrice)}</h1>
        </div>
      )}
    </div>
  );
}

export default App;