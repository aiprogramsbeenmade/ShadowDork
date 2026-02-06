import os
import exifread
import folium
from core.base_module import BaseModule


class MetadataMapper(BaseModule):
    def __init__(self, input_dir="data/input", output_file="data/output/map.html"):
        self.input_dir = input_dir
        self.output_file = output_file
        self.points = []

    def _convert_to_degrees(self, value):
        """Helper per convertire coordinate EXIF in gradi decimali."""
        d = float(value.values[0].num) / float(value.values[0].den)
        m = float(value.values[1].num) / float(value.values[1].den)
        s = float(value.values[2].num) / float(value.values[2].den)
        return d + (m / 60.0) + (s / 3600.0)

    def run(self):
        # Scansione file
        for filename in os.listdir(self.input_dir):
            if filename.lower().endswith(('jpg', 'jpeg', 'png')):
                path = os.path.join(self.input_dir, filename)
                with open(path, 'rb') as f:
                    tags = exifread.process_file(f)
                    lat = tags.get('GPS GPSLatitude')
                    lon = tags.get('GPS GPSLongitude')

                    if lat and lon:
                        lat_deg = self._convert_to_degrees(lat)
                        lon_deg = self._convert_to_degrees(lon)
                        self.points.append([lat_deg, lon_deg, filename])

        if self.points:
            # Creazione mappa con Folium
            m = folium.Map(location=[self.points[0][0], self.points[0][1]], zoom_start=12)
            for p in self.points:
                folium.Marker([p[0], p[1]], popup=p[2]).add_to(m)
            m.save(self.output_file)
            return f"Mappa generata con {len(self.points)} punti in {self.output_file}"
        return "Nessun dato GPS trovato."