import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';

@Injectable({ providedIn: 'root' })
export class ConfigService {
  constructor(private http: HttpClient) {}

  getSite(tenant: string = 'default'): Observable<any> {
    return this.http.get(`/v1/settings/site`, { params: { tenant } });
  }

  getTheme(tenant: string = 'default'): Observable<any> {
    return this.http.get(`/v1/settings/theme`, { params: { tenant } });
  }
}
