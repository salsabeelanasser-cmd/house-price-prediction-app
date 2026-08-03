import React, { useState } from 'react';
import locations from '../locations.json';

// تعريف البيانات مباشرة هنا لتفادي أي مشاكل في الاستيراد
export interface PredictionRequest {
  carpet_area_sqft: number;
  floor_num: number;
  bathroom: number;
  balcony: number;
  location_grouped: string;
  Furnishing: string;
  Transaction: string;
  Ownership: string;
  facing: string;
}

interface Props {
  onSubmit: (data: PredictionRequest) => void;
  isLoading: boolean;
}

export const PredictionForm: React.FC<Props> = ({ onSubmit, isLoading }) => {
  const [formData, setFormData] = useState<PredictionRequest>({
    carpet_area_sqft: 1000,
    floor_num: 2,
    bathroom: 2,
    balcony: 1,
    location_grouped: locations[0] || 'other',
    Furnishing: 'Semi-Furnished',
    Transaction: 'Resale',
    Ownership: 'Freehold',
    facing: 'East',
  });

  const [validationError, setValidationError] = useState<string>('');

  const handleChange = (e: React.ChangeEvent<HTMLInputElement | HTMLSelectElement>) => {
    const { name, value, type } = e.target;
    setFormData((prev) => ({
      ...prev,
      [name]: type === 'number' ? parseFloat(value) || 0 : value,
    }));
  };

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    if (formData.carpet_area_sqft <= 0) {
      setValidationError('برجاء إدخال مساحة الشقة أكبر من الصفر.');
      return;
    }
    setValidationError('');
    onSubmit(formData);
  };

  return (
    <form onSubmit={handleSubmit} style={{ textAlign: 'right', direction: 'rtl', maxWidth: '500px', margin: 'auto', padding: '20px', border: '1px solid #ddd', borderRadius: '10px', background: '#fff' }}>
      <h2 style={{ textAlign: 'center' }}>🏡 حساب سعر العقار المتوقع</h2>

      {validationError && <p style={{ color: 'red', textAlign: 'center' }}>{validationError}</p>}

      <div style={{ marginBottom: '12px' }}>
        <label>مساحة الشقة (sqft): </label>
        <input type="number" name="carpet_area_sqft" value={formData.carpet_area_sqft} onChange={handleChange} style={{ width: '100%', padding: '8px', marginTop: '5px' }} required />
      </div>

      <div style={{ marginBottom: '12px' }}>
        <label>رقم الطابق: </label>
        <input type="number" name="floor_num" value={formData.floor_num} onChange={handleChange} style={{ width: '100%', padding: '8px', marginTop: '5px' }} required />
      </div>

      <div style={{ marginBottom: '12px' }}>
        <label>عدد الحمامات: </label>
        <input type="number" name="bathroom" value={formData.bathroom} onChange={handleChange} style={{ width: '100%', padding: '8px', marginTop: '5px' }} required />
      </div>

      <div style={{ marginBottom: '12px' }}>
        <label>عدد البلكونات: </label>
        <input type="number" name="balcony" value={formData.balcony} onChange={handleChange} style={{ width: '100%', padding: '8px', marginTop: '5px' }} required />
      </div>

      <div style={{ marginBottom: '12px' }}>
        <label>المنطقة / الموقع: </label>
        <select name="location_grouped" value={formData.location_grouped} onChange={handleChange} style={{ width: '100%', padding: '8px', marginTop: '5px' }}>
          {locations.map((loc) => (
            <option key={loc} value={loc}>{loc}</option>
          ))}
        </select>
      </div>

      <div style={{ marginBottom: '12px' }}>
        <label>حالة التشطيب: </label>
        <select name="Furnishing" value={formData.Furnishing} onChange={handleChange} style={{ width: '100%', padding: '8px', marginTop: '5px' }}>
          <option value="Furnished">مفروش (Furnished)</option>
          <option value="Semi-Furnished">نصف مفروش (Semi-Furnished)</option>
          <option value="Unfurnished">غير مفروش (Unfurnished)</option>
        </select>
      </div>

      <div style={{ marginBottom: '12px' }}>
        <label>نوع المعاملة: </label>
        <select name="Transaction" value={formData.Transaction} onChange={handleChange} style={{ width: '100%', padding: '8px', marginTop: '5px' }}>
          <option value="Resale">إعادة بيع (Resale)</option>
          <option value="New Property">عقار جديد (New Property)</option>
        </select>
      </div>

      <div style={{ marginBottom: '12px' }}>
        <label>نوع الملكية: </label>
        <select name="Ownership" value={formData.Ownership} onChange={handleChange} style={{ width: '100%', padding: '8px', marginTop: '5px' }}>
          <option value="Freehold">Freehold</option>
          <option value="Leasehold">Leasehold</option>
          <option value="Power of Attorney">Power of Attorney</option>
        </select>
      </div>

      <div style={{ marginBottom: '15px' }}>
        <label>اتجاه الواجهة (Facing): </label>
        <select name="facing" value={formData.facing} onChange={handleChange} style={{ width: '100%', padding: '8px', marginTop: '5px' }}>
          <option value="East">شرقي (East)</option>
          <option value="West">غربي (West)</option>
          <option value="North">شمالي (North)</option>
          <option value="South">جنوبي (South)</option>
        </select>
      </div>

      <button type="submit" disabled={isLoading} style={{ width: '100%', padding: '12px', background: '#007bff', color: '#fff', border: 'none', borderRadius: '5px', fontSize: '16px', cursor: 'pointer' }}>
        {isLoading ? 'جاري التنبؤ بالسعر...' : 'احسب السعر المتوقع'}
      </button>
    </form>
  );
};