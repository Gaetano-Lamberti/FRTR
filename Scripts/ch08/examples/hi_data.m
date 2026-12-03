% Case study 8.1 - H2 + I2 = 2 HI at 673.15 K and 1 bar: data, rate law, feed
R = 8.314;  T = 673.15;  p = 1e5;             % J/(mol K), K, Pa
k0f = 1e8;  Ef = 165e3;                       % m3/(mol s) (= 1e11 L/(mol s)), J/mol
kf = k0f*exp(-Ef/(R*T))*3600;                 % m3/(mol h)
K = 54.0*exp(9.48e3/R*(1/T - 1/700));         % van 't Hoff from KC = 54 at 700 K
kb = kf/K;                                    % m3/(mol h)
CA0 = p/(R*T)/2;                              % mol/m3, equimolar H2 + I2
Xe = sqrt(K)/(2 + sqrt(K));                   % equilibrium conversion
r = @(X) kf*CA0^2*((1 - X).^2 - 4*X.^2/K);    % -rA, mol/(m3 h), Eq. (8.2)
alpha = kf - 4*kb;                            % Eq. (8.4): batch time
y = sort(roots([alpha, -2*kf*CA0, kf*CA0^2]));  y1 = y(1);  y2 = y(2);
t_batch = @(X) log(y1*(y2 - CA0*X)./(y2*(y1 - CA0*X)))/(alpha*(y2 - y1));
tr = 7;  td = 1;                              % h, reaction and dead time
X = fzero(@(x) t_batch(x) - tr, [0, Xe - 1e-9]);   % design conversion
nHI = 200/0.12791/24;                         % mol/h of HI (200 kg/day)
nA0 = nHI/(2*X);  v0 = nA0/CA0;               % feed: mol/h of H2, m3/h
