% Example 5.7 - semibatch reactor vs batch, A + B -> R
k = 2.0;  vf = 0.50;      % m3/(kmol h), feed rate m3/h
CBf = 4.0;  tf = 1.0;     % feed kmol/m3, end of feed h
sb = @(t, y) rhs(t, y, k, vf*(t < tf), CBf);  % Eqs. (5.14)
y0 = [2.0; 0.0; 1.0];                         % kmol A, kmol B, m3
opt = odeset('RelTol', 1e-9, 'MaxStep', 0.005);
[~, Y] = ode45(sb, [0 1 3], y0, opt);
fprintf('semibatch: XA(1 h) = %.2f, XA(3 h) = %.3f\n', ...
        1 - Y(2:3, 1)/2)
for dt = [0.05 0.025]          % Euler, as in the spreadsheet
    y = y0;  t = 0;
    for i = 1:round(3/dt)
        y = y + dt*sb(t, y);  t = t + dt;
    end
    fprintf('  Euler dt = %.3f h: XA(3 h) = %.3f\n', dt, 1 - y(1)/2)
end
batch = @(t, y) -k*y(1)*y(2)/1.5*[1; 1];      % all mixed at t = 0
[~, Yb] = ode45(batch, [0 1 3], [2; 2], opt);
fprintf('batch:     XA(1 h) = %.2f, XA(3 h) = %.2f\n', ...
        1 - Yb(2:3, 1)/2)
[~, Y] = ode45(sb, linspace(0, 3, 601), y0, opt);
fprintf('max rV: semibatch %.1f, batch %.1f kmol/h\n', ...
        max(k*Y(:,1).*Y(:,2)./Y(:,3)), k*2*2/1.5)

function dy = rhs(~, y, k, feed, CBf)
rV = k*y(1)*y(2)/y(3);                        % r V = k CA CB V
dy = [-rV; feed*CBf - rV; feed];
end
