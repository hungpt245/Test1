import { useState } from "react";
import { Button } from "@/components/ui/button";
import { Card, CardContent } from "@/components/ui/card";
import { Camera, MapPin } from "lucide-react";
import { motion } from "framer-motion";

export default function FaceIDAttendance() {
  const [image, setImage] = useState(null);
  const [status, setStatus] = useState("Chưa chấm công");
  const [location, setLocation] = useState(null);
  const [history, setHistory] = useState([]);

  const handleCapture = () => {
    setStatus("Đang nhận diện...");
    setTimeout(() => {
      setStatus("Chấm công thành công!");
      const timestamp = new Date().toLocaleString();
      setHistory([...history, { time: timestamp, location }]);
    }, 2000);
  };

  const getLocation = () => {
    if (navigator.geolocation) {
      navigator.geolocation.getCurrentPosition((position) => {
        setLocation(`${position.coords.latitude}, ${position.coords.longitude}`);
      });
    } else {
      setLocation("Không xác định");
    }
  };

  return (
    <div className="flex flex-col items-center justify-center min-h-screen bg-gray-100 p-4">
      <Card className="w-96 shadow-xl">
        <CardContent className="p-6 flex flex-col items-center">
          <h2 className="text-xl font-semibold mb-4">Chấm Công FaceID</h2>
          <motion.div whileHover={{ scale: 1.05 }}>
            <div className="w-48 h-48 bg-gray-300 flex items-center justify-center rounded-full mb-4">
              {image ? <img src={image} alt="Face" className="w-full h-full rounded-full" /> : <Camera size={48} />}
            </div>
          </motion.div>
          <Button onClick={handleCapture} className="w-full mb-2">Quét Khuôn Mặt</Button>
          <Button onClick={getLocation} className="w-full mb-2 flex items-center gap-2">
            <MapPin size={18} /> Lấy vị trí
          </Button>
          <p className="text-gray-700 text-sm">Trạng thái: {status}</p>
          <p className="text-gray-700 text-sm">Vị trí: {location || "Chưa cập nhật"}</p>
        </CardContent>
      </Card>
      <Card className="w-96 mt-4 shadow-xl">
        <CardContent className="p-6">
          <h2 className="text-lg font-semibold mb-4">Lịch sử chấm công</h2>
          <ul className="text-sm text-gray-700">
            {history.length === 0 ? (
              <li>Chưa có dữ liệu</li>
            ) : (
              history.map((entry, index) => (
                <li key={index} className="mb-2">{entry.time} - {entry.location}</li>
              ))
            )}
          </ul>
        </CardContent>
      </Card>
    </div>
  );
}
